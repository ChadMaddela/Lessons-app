// Drives the Conceptual questions and Rate screens in headless Edge with the real offline model (Ollama, 9B):
// drafts 5 questions for one open lesson, keeps one with a changed key, rejects one, undoes, and checks the totals.
// Usage: node scripts/ui_check_questions.mjs <lesson-id> <screenshot-dir>   (app on 127.0.0.1:8000, dev data)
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
const PORT = 9338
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

check('lesson questions screen loads', await go(`/lessons/${LESSON}/questions`, `/Draft questions/.test(document.body.textContent)`))
check('Ollama and the 9B model are ready', await run(`!/Ollama is not answering/.test($text()) && /qwen3.5:9b/.test($text())`))
const before = await run(`Number(($text().match(/([0-9]+) questions ·/) || [0, 0])[1])`)
await run(`document.querySelector('select').value = '5'; document.querySelector('select').dispatchEvent(new Event('change', { bubbles: true })); true`)
await run(`$click('Draft questions')`)
check('drafting finishes', await waitFor(`/Drafted [0-9]+ question/.test($text())`, 240000))
await waitFor(`Number(($text().match(/([0-9]+) questions ·/) || [0, 0])[1]) > ${before}`)
const after = await run(`Number(($text().match(/([0-9]+) questions ·/) || [0, 0])[1])`)
check(`new drafts listed (${after - before})`, after > before)
await shot('1-drafted')

check('rate screen loads', await go(`/lessons/${LESSON}/rate`, `!!document.querySelector('.rate h2')`))
const rated0 = await run(`Number($text().match(/Rated ([0-9]+) of/)[1])`)
check("the model's key is preselected", await run(`document.querySelector('.choice.picked .tag') !== null`))
await shot('2-rate')
const stem1 = await run(`document.querySelector('.rate h2').textContent`)
const proposed = await run(`[...document.querySelectorAll('.choice')].findIndex(c => c.querySelector('.tag'))`)
const other = (proposed + 1) % 4
{
  await run(`window.dispatchEvent(new KeyboardEvent('keydown', { key: '${other + 1}' })); true`)
  check('number key picks another answer', await waitFor(`[...document.querySelectorAll('.choice')].findIndex(c => c.classList.contains('picked')) === ${other}`))
  await run(`window.dispatchEvent(new KeyboardEvent('keydown', { key: 'k' })); true`)
}
check('K keeps it and shows the next question', await waitFor(`document.querySelector('.rate h2')?.textContent !== ${JSON.stringify(stem1)} || /Nothing left/.test($text())`))
check('kept count and changed key are counted', await waitFor(`/Rated ${rated0 + 1} of 50/.test($text()) && /kept after you changed the key/.test($text())`))
await run(`$click('unclear')`)
check('reject with a reason', await waitFor(`/Rated ${rated0 + 2} of 50/.test($text()) && /unclear [0-9]/.test($text())`))
await run(`$click('Undo')`)
check('undo puts it back', await waitFor(`/Rated ${rated0 + 1} of 50/.test($text())`))
await run(`$click('Undo')`)  // and the kept one too: this check leaves no decisions behind
check('second undo leaves nothing rated by this check', await waitFor(`/Rated ${rated0} of 50/.test($text())`))
await shot('3-after')

check('all-lessons rate screen loads', await go('/questions', `/Rate conceptual questions/.test(document.body.textContent) && /By lesson/.test(document.body.textContent)`))
await shot('4-all')

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
