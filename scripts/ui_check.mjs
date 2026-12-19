// Drives the Lesson screen in headless Edge, the way a user would: edit a slide's text, save, build, and check the
// new deck version appears. Screenshots go to the folder given as the second argument.
// Usage: node scripts/ui_check.mjs <lessonId> <screenshot-dir>   (app running on http://127.0.0.1:8000, dev data)
import { spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const [lessonId = '1', shots = join(tmpdir(), 'lessons-ui')] = process.argv.slice(2)
mkdirSync(shots, { recursive: true })
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9333
const edge = spawn(EDGE, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--remote-allow-origins=*',
  `--user-data-dir=${mkdtempSync(join(tmpdir(), 'edge-'))}`, '--window-size=1400,1300', 'about:blank'], { stdio: 'ignore' })
const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

let targets
for (let i = 0; i < 40 && !targets; i++) {
  await sleep(250)
  targets = await fetch(`http://127.0.0.1:${PORT}/json/list`).then((r) => r.json()).catch(() => null)
}
const ws = new WebSocket(targets.find((t) => t.type === 'page').webSocketDebuggerUrl)
await new Promise((r) => ws.addEventListener('open', r))
let nextId = 0
const pending = new Map()
ws.addEventListener('message', (e) => {
  const msg = JSON.parse(e.data)
  if (msg.id && pending.has(msg.id)) pending.get(msg.id)(msg)
})
const send = (method, params = {}) => new Promise((resolve) => {
  const id = ++nextId
  pending.set(id, resolve)
  ws.send(JSON.stringify({ id, method, params }))
})
const run = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.result.value
const waitFor = async (expr, ms = 10000) => {
  for (const t0 = Date.now(); Date.now() - t0 < ms; await sleep(300)) if (await run(expr)) return true
  return false
}
const shot = async (name) => {
  const { result } = await send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true })
  writeFileSync(join(shots, `${name}.png`), Buffer.from(result.data, 'base64'))
}
const results = []
const check = (name, ok) => { results.push(ok); console.log(`${ok ? 'PASS' : 'FAIL'}: ${name}`) }

// Helpers inside the page: click a button by its text, type into a React-controlled field.
const helpers = `
  window.$click = (text, root = document) => { const b = [...root.querySelectorAll('button')].find(x => x.textContent.includes(text)); if (!b || b.disabled) return false; b.click(); return true };
  window.$type = (el, value) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, value); el.dispatchEvent(new Event('input', { bubbles: true })); return true };
  window.$rows = () => [...document.querySelectorAll('tbody tr')].map(r => r.cells[0].textContent + ' | ' + r.cells[4].textContent);
  true`

await send('Page.enable')
await send('Runtime.enable')
await send('Page.navigate', { url: `http://127.0.0.1:8000/lessons/${lessonId}` })
check('lesson screen loads', await waitFor(`!!document.querySelector('.slidelist')`))
await run(helpers)
const before = await run(`$rows().length`)

await run(`$click('Counting unknowns', document.querySelector('.slidelist'))`)
await waitFor(`document.querySelector('.slideform h3').textContent.includes('Slide 10')`)
const edited = 'Two equations can find at most two unknowns for each particle (edited in the app).'
await run(`$type(document.querySelectorAll('.slideform fieldset textarea')[1], ${JSON.stringify(edited)})`)
check('editing enables Save', await waitFor(`!document.querySelector('.slideform button.primary').disabled`))
await shot('1-editing')

await run(`$click('Save as new spec version')`)
check('save creates the next spec version', await waitFor(`document.querySelector('.slideform .okline')?.textContent.startsWith('Saved as spec v')`))
const savedText = await run(`document.querySelector('.slideform .okline').textContent`)
console.log('  ' + savedText)
await shot('2-saved')

await run(`$click('Build slides')`)
check('build starts', await waitFor(`document.querySelector('.status')?.textContent.length > 0`))
check('build finishes', await waitFor(`/Built Slides v\\d+/.test(document.querySelector('.status').textContent)`, 400000))
console.log('  ' + (await run(`document.querySelector('.status').textContent`)))
await sleep(1500)
const rows = await run(`$rows()`)
rows.forEach((r) => console.log('  ' + r))
check('a new version is listed and older ones are kept', rows.length === before + 1)
await shot('3-built')

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
