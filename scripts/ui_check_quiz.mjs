// Drives the Quiz and Table of specifications screens in headless Edge on dev data: uses two kept questions, saves
// them into a quiz, builds the quiz, key and Moodle file, releases it for Google Forms, fills and saves a table.
// Usage: node scripts/ui_check_quiz.mjs <lesson-id> <screenshot-dir>   (app on 127.0.0.1:8000, dev data)
import { spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const LESSON = Number(process.argv[2])
process.argv.splice(2, 1)
const [shots = join(tmpdir(), 'lessons-ui-questions')] = process.argv.slice(2)
const BASE = 'http://127.0.0.1:8000'
mkdirSync(shots, { recursive: true })
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9339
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
  window.$btn = (text) => [...document.querySelectorAll('button, a')].find(x => x.textContent.trim().startsWith(text));
  window.$click = (text) => { const b = $btn(text); if (!b || b.disabled) return false; b.click(); return true };
  window.$tick = (text) => { const l = [...document.querySelectorAll('label')].find(x => x.textContent.includes(text)); l.querySelector('input').click(); return true };
  window.$text = () => document.body.textContent;
  true`
const go = async (path, ready) => {
  await send('Page.navigate', { url: BASE + path })
  const ok = await waitFor(ready)
  await run(helpers)
  return ok
}

await send('Page.enable')
const put = (path, body) => run(`fetch('/api/${path}', { method: 'PUT', headers: { 'Content-Type': 'application/json',
  'X-CSRFToken': document.cookie.match(/csrftoken=([^;]+)/)[1] }, body: JSON.stringify(${JSON.stringify(body)}) }).then(r => r.ok)`)

check('quiz screen loads', await go(`/lessons/${LESSON}/quiz`, `/Quiz:/.test(document.body.textContent)`))
// two of Chad's kept questions, used as they are; only if fewer are kept, two drafts are kept for the check and put
// back to draft at the end
const qs = await run(`fetch('/api/lessons/${LESSON}/questions').then(r => r.json()).then(d => d.questions.map(q => [q.id, q.status, q.proposed]))`)
let mine = qs.filter((q) => q[1] === 'kept').slice(0, 2)
const borrowed = mine.length === 2 ? [] : qs.filter((q) => q[1] === 'draft').slice(0, 2 - mine.length)
for (const [id, , p] of borrowed) await put(`questions/${id}`, { status: 'kept', answer: p })
mine = [...mine, ...borrowed]
check('two kept questions to use', mine.length === 2)
await put(`lessons/${LESSON}/quiz`, { question_ids: mine.map((q) => q[0]), problems: [] })
check('kept questions are listed', await go(`/lessons/${LESSON}/quiz`, `/Conceptual questions you kept \\([0-9]+\\)/.test(document.body.textContent)`))
await run(`$click('Save quiz items')`)
check('saved into the spec', await waitFor(`/Saved into lesson spec v[0-9]+: 2 items/.test($text())`))
check('items listed with points', await waitFor(`/In the spec now \\(2 items, 2 points\\)/.test($text())`))
const files0 = await run(`document.querySelectorAll('tbody tr').length`)
await run(`$click('Build quiz and key')`)
check('quiz and key built', await waitFor(`document.querySelectorAll('tbody tr').length >= ${files0 + 2}`, 60000))
check('files are named Quiz vN and Quiz Key vN', await run(`/Quiz v[0-9]+\\.docx/.test($text()) && /Quiz Key v[0-9]+\\.docx/.test($text())`))
check('Moodle file built with the quiz', await run(`/Quiz v[0-9]+ Moodle\\.xml/.test($text())`))
await shot('1-quiz')
await run(`$click('OK to release')`)
check('release panel shows every right answer', await waitFor(`document.querySelectorAll('[aria-label="Release for Google Forms"] .tag').length === 2`))
check('release needs the box ticked', await run(`$btn('Release and write the script').disabled`))
await run(`$tick('I release this quiz')`)
await shot('1b-release')
await run(`$click('Release and write the script')`)
check('released: Google Forms script written', await waitFor(`/Released Quiz v[0-9]+/.test($text()) && /Google Forms\\.gs/.test($text())`))

const course = await run(`fetch('/api/lessons/${LESSON}/quiz').then(r => r.json()).then(d => d.lesson.course_id)`)
check('table screen loads', await go(`/courses/${course}/tos`, `!!document.querySelector('tfoot')`))
await run(`(() => { const i = [...document.querySelectorAll('label')].find(l => l.textContent.startsWith('Items')).querySelector('input');
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(i, '40'); i.dispatchEvent(new Event('input', { bubbles: true })); return true })()`)
check('totals follow the item count', await waitFor(`(() => { const c = [...document.querySelectorAll('tfoot td')].map(t => t.textContent);
  return c[2] === '40' && Number(c[3]) + Number(c[4]) + Number(c[5]) === 40 })()`))
check('rows add up to the total', await run(`[...document.querySelectorAll('tbody tr')].reduce((s, r) => s + Number(r.children[3].textContent || 0), 0) === 40`))
await shot('2-tos')
await run(`$click('Save as Word')`)
check('table saved as Word', await waitFor(`/Saved Table of Specifications - Midterm v[0-9]+\\.docx/.test($text())`))
await shot('3-tos-saved')

for (const [id] of borrowed) await put(`questions/${id}`, { status: 'draft' })
check('borrowed drafts (if any) are back to draft', await run(`fetch('/api/lessons/${LESSON}/questions').then(r => r.json()).then(d => d.questions.filter(q => [${borrowed.map((x) => x[0])}].includes(q.id)).every(q => q.status === 'draft'))`))

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
