// Drives the Lesson draft review, Outgoing log and Lesson screens in headless Edge, the way a user would: a seeded
// lesson with an approved outline is released, drafted for real (with no keys in .env, so the gate must refuse and
// the screen must say why), then drafted again through the test suite's fake network, reviewed, approved into a
// lesson spec, and built into slides. Fake text only; no internet is used.
// Usage: node scripts/ui_check_draft.mjs <screenshot-dir>   (app on http://127.0.0.1:8000, TEACHING_ROOT = dev-data)
import { execFileSync, spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const [shots = join(tmpdir(), 'lessons-ui-draft')] = process.argv.slice(2)
const BASE = 'http://127.0.0.1:8000'
mkdirSync(shots, { recursive: true })
const py = (...args) => execFileSync('.venv\\Scripts\\python', ['scripts\\phase5_seed.py', ...args], { encoding: 'utf8' }).trim()
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9336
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
await send('Runtime.enable')

const id = Number(py('lesson'))
check('seeded a lesson with an approved outline', id > 0)

check('lesson page says how to get a spec', await go(`/lessons/${id}`, `/Build slides needs a lesson spec/.test(document.body.textContent)`))
check('Build slides is off without a spec', await run(`$btn('Build slides').disabled`))
await shot('1-lesson-no-spec')

check('draft screen loads', await go(`/lessons/${id}/draft`, `/What leaves this PC/.test(document.body.textContent)`))
check('it lists exactly the 7 texts that would go', await run(`document.querySelectorAll('.panel tbody tr').length === 7`))
check('it warns about the free tier', await run(`/may use what you send/.test($text())`))
check('Draft is off before release', await run(`$btn('Draft with Gemini').disabled`))
check('Release is off until OK is ticked', await run(`$btn('Release').disabled`))
await run(`$tick('OK to send')`)
await run(`$click('Release')`)
check('outline released', await waitFor(`/Released for sending/.test($text())`))
await shot('2-released')

await run(`$click('Draft with Gemini')`)
check('without keys the draft stops and says why', await waitFor(`/GEMINI_API_KEY is not set/.test($text())`, 30000))
await shot('3-no-key')

check('outgoing log loads', await go('/outgoing', `document.querySelectorAll('tbody tr').length > 0`))
check('log shows the refusals, no lesson text', await run(`/refused/.test($text()) && !/Free-body diagrams/.test($text())`))
await shot('4-outgoing')

console.log(`  fake draft: ${py('draft', String(id))}`)
check('review screen shows the draft', await go(`/lessons/${id}/draft`, `/Concept slides/.test(document.body.textContent)`))
check('checks are listed', await run(`document.querySelectorAll('.flags li').length > 0`))
check('approval waits for the claims', await run(`$btn('Approve draft').disabled`))
await shot('5-review')
await run(`$click('Accept the')`)
await run(`$click('Save changes')`)
check('claims saved', await waitFor(`!$btn('Approve draft')?.disabled`))
await run(`$click('Approve draft')`)
check('approval makes the lesson spec', await waitFor(`/lesson spec v1 was made/.test($text())`))
await shot('6-approved')

check('lesson page has spec v1', await go(`/lessons/${id}`, `/Spec v1/.test(document.body.textContent)`))
await run(`$click('Build slides')`)
check('slides build from the drafted spec', await waitFor(`/Slides v1/.test($text()) || document.querySelectorAll('.outputs li, table.outputs tbody tr').length > 0`, 300000))
await shot('7-built')

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
