// Drives the Syllabus review and Outline review screens in headless Edge, the way a user would: make a course,
// upload a fake syllabus, correct one topic, save, check the fit, approve the topics, then edit and approve one
// lesson outline. Screenshots go to the folder given as the second argument.
// Usage: node scripts/ui_check_syllabus.mjs <syllabus.docx|pdf> <screenshot-dir>   (app on http://127.0.0.1:8000, dev data)
import { spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'

const [file = 'dev-data/syllabi/obe_table.docx', shots = join(tmpdir(), 'lessons-ui-syllabus')] = process.argv.slice(2)
const BASE = 'http://127.0.0.1:8000'
mkdirSync(shots, { recursive: true })
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9335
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
const send = (method, params = {}) => new Promise((resolve_) => {
  const id = ++nextId
  pending.set(id, resolve_)
  ws.send(JSON.stringify({ id, method, params }))
})
const run = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.result.value
const waitFor = async (expr, ms = 15000) => {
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
  window.$click = (text, root = document) => { const b = [...root.querySelectorAll('button, a')].find(x => x.textContent.trim().startsWith(text)); if (!b || b.disabled) return false; b.click(); return true };
  window.$type = (el, value) => { const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
    Object.getOwnPropertyDescriptor(proto, 'value').set.call(el, value); el.dispatchEvent(new Event('input', { bubbles: true })); return true };
  window.$csrf = () => document.cookie.match(/csrftoken=([^;]+)/)[1];
  true`
const go = async (path, ready) => {
  await send('Page.navigate', { url: BASE + path })
  const ok = await waitFor(ready)
  await run(helpers)
  return ok
}

await send('Page.enable')
await send('Runtime.enable')
await send('DOM.enable')

// a fresh course, through the API the Courses screen uses
await go('/', `!!document.querySelector('h1')`)
const course = await run(`fetch('/api/courses', { method: 'POST', headers: { 'Content-Type': 'application/json', 'X-CSRFToken': $csrf() },
  body: JSON.stringify({ name: 'Syllabus check ${Date.now()}', code: 'Statics', term: '2026-2027 Sem 2' }) }).then(r => r.json())`)
check('course made', !!course.id)

check('syllabus screen loads', await go(`/courses/${course.id}/syllabus`, `!!document.querySelector('input[type=file]')`))
const { root } = (await send('DOM.getDocument')).result
const { nodeId } = (await send('DOM.querySelector', { nodeId: root.nodeId, selector: 'input[type=file]' })).result
await send('DOM.setFileInputFiles', { nodeId, files: [resolve(file)] })
await run(`$click('Read syllabus')`)
check('file is read into the table', await waitFor(`document.querySelectorAll('table.edit tbody tr').length > 0`))
const read = await run(`document.querySelectorAll('table.edit tbody tr').length`)
console.log(`  rows read: ${read}`)
check('fit table has a row per week', await run(`[...document.querySelectorAll('table')].at(-1).querySelectorAll('tbody tr').length === 18`))
const flags = await run(`document.querySelectorAll('.flags li').length`)
console.log(`  fit flags: ${flags}`)
await shot('1-read')

await run(`(() => { const box = document.querySelector('[aria-label="Row 1 topic"]'); $type(box, box.value + ' (checked)') })()`)
check('editing enables Save', await waitFor(`!!$click('Save changes')`))
check('one correction counted', await waitFor(`/\\b1 correction since reading/.test(document.body.textContent)`))
await run(`$click('Approve topics')`)
check('approval makes lessons', await waitFor(`/New lessons: week/.test(document.body.textContent)`))
console.log('  ' + (await run(`[...document.querySelectorAll('.checks li')].map(l => l.textContent).join(' | ')`)))
check('topics show as approved', await run(`/Topics approved/.test(document.body.textContent)`))
await shot('2-approved')

check('outline screen loads', await go(`/courses/${course.id}/outlines`, `document.querySelectorAll('.slidelist li').length > 0`))
const lessons = await run(`document.querySelectorAll('.slidelist li').length`)
console.log(`  lessons with outlines: ${lessons}`)
await run(`[...document.querySelectorAll('.slidelist button')].find(b => b.querySelector('.slideno').textContent === '4').click()`)
check('week 4 editor opens', await waitFor(`document.querySelector('.slideform h3')?.textContent.startsWith('Week 4')`))
const sub = `[...document.querySelectorAll('.slideform label')].find(l => l.textContent.startsWith('Subtopics')).querySelector('textarea')`
await run(`$type(${sub}, ${sub}.value + '\\nLami’s theorem')`)
await run(`$click('Save outline')`)
check('saved outline is a draft, edited by you', await waitFor(`/edited by you/.test(document.querySelector('.slideform').textContent)`))
await run(`$click('Approve outline')`)
check('outline approved', await waitFor(`/Approved/.test(document.querySelector('.slideform h3').textContent)`))
await shot('3-outline')

check('course page shows outline states', await go(`/courses/${course.id}`, `document.querySelectorAll('tbody tr').length >= 16`))
check('one outline approved, others draft', await run(`[...document.querySelectorAll('tbody tr')].filter(r => r.textContent.includes('Approved')).length === 1`))
await shot('4-course')

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
