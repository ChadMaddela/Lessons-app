// Drives the Problem templates and Exam screens in headless Edge, the way a user would: check each template's hand
// example, sign it off, make an exam on the course page, build Set A and Set B, and check the four files appear.
// At the end it withdraws the sign-offs it made, so the instructor still signs off the templates himself.
// Usage: node scripts/ui_check_exam.mjs <courseId> <screenshot-dir>   (app running on http://127.0.0.1:8000, dev data)
import { spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const [courseId = '1', shots = join(tmpdir(), 'lessons-ui-exam')] = process.argv.slice(2)
const BASE = 'http://127.0.0.1:8000'
mkdirSync(shots, { recursive: true })
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9334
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
const helpers = `
  window.confirm = () => true;
  window.$click = (text, root = document) => { const b = [...root.querySelectorAll('button')].find(x => x.textContent.includes(text)); if (!b || b.disabled) return false; b.click(); return true };
  window.$type = (el, value) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, value); el.dispatchEvent(new Event('input', { bubbles: true })); return true };
  true`
const go = async (path, ready) => {
  await send('Page.navigate', { url: BASE + path })
  const ok = await waitFor(ready)
  await run(helpers)
  return ok
}

await send('Page.enable')
await send('Runtime.enable')

check('template list loads', await go('/templates', `document.querySelectorAll('tbody tr').length === 3`))
const ids = await run(`[...document.querySelectorAll('tbody a')].map(a => a.getAttribute('href').split('/').pop())`)
check('every hand example passes', await run(`[...document.querySelectorAll('tbody tr')].every(r => r.cells[3].textContent === 'Pass')`))
await shot('1-templates')

const signedByUs = []
for (const id of ids) {
  check(`${id}: page loads with a diagram`, await go(`/templates/${id}`, `document.querySelectorAll('img.figure').length === 2 && [...document.images].every(i => i.complete && i.naturalWidth > 0)`))
  check(`${id}: limiting cases pass`, await run(`[...document.querySelectorAll('.checks .tag')].every(t => t.textContent === 'Pass')`))
  check(`${id}: sample has 4 choices per part`, await run(`[...document.querySelectorAll('.choices')].every(u => u.children.length === 4)`))
  const firstText = await run(`document.querySelector('.parts').previousElementSibling.previousElementSibling.textContent`)
  await run(`$click('Show another sample')`)
  check(`${id}: another sample differs`, await waitFor(`document.querySelector('.parts').previousElementSibling.previousElementSibling.textContent !== ${JSON.stringify(firstText)}`))
  if (await run(`$click('Sign off this template')`)) {
    signedByUs.push(id)
    check(`${id}: sign off`, await waitFor(`document.querySelector('.panel').textContent.includes('Signed off')`))
  }
  if (id === ids[0]) await shot('2-template')
}

check('course page shows the exam form', await go(`/courses/${courseId}`, `!!document.getElementById('new-exam')`))
const name = `UI check ${Date.now()}`
const form = `document.getElementById('new-exam').closest('form')`
await run(`$type(${form}.querySelector('[name=name]'), ${JSON.stringify(name)})`)
await run(`$type(${form}.querySelector('[name=title]'), 'Midterm Examination')`)
const counts = { two_cable: [2, 10], beam_point_udl: [1, 15], ladder_wall: [1, 20] }
for (const [id, [n, p]] of Object.entries(counts)) {
  const row = `[...document.querySelectorAll('.itemgrid tbody tr')].find(r => r.querySelector('a').getAttribute('href').endsWith('/${id}'))`
  await run(`$type(${row}.querySelectorAll('input')[0], '${n}')`)
  await run(`$type(${row}.querySelectorAll('input')[1], '${p}')`)
}
check('total updates live', await waitFor(`document.querySelector('.itemgrid tfoot .num').textContent === '55'`))
await shot('3-new-exam')
await run(`$click('Save exam')`)
check('saving opens the exam page', await waitFor(`location.pathname.startsWith('/exams/') && !!document.querySelector('.actions')`))
await run(helpers)
await run(`$click('Build Set A and Set B')`)
check('build finishes with the key check', await waitFor(`/no wrong key/.test(document.querySelector('.status')?.textContent ?? '')`, 120000))
console.log('  ' + (await run(`document.querySelector('.status').textContent`)))
check('four files are listed', await waitFor(`[...document.querySelectorAll('tbody tr')].filter(r => /\\.docx$/.test(r.cells[0].textContent)).length === 4`))
check('item numbers fill the table of specifications', await run(`document.querySelector('tbody tr').textContent.includes('Set A:')`))
await shot('4-exam-built')

for (const id of signedByUs) await run(`fetch('/api/templates/${id}/withdraw', { method: 'POST', headers: { 'X-CSRFToken': document.cookie.match(/csrftoken=([^;]+)/)[1], 'Content-Type': 'application/json' }, body: '{}' }).then(r => r.ok)`)
console.log(`  withdrew the ${signedByUs.length} sign-off(s) this check made`)

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
