// Drives the Library, Book pages and Citation check screens in headless Edge, the way a user would: a fake textbook
// is added and indexed, three lessons get claims, pages are found and accepted, the See also pages go into the spec,
// and the citation check sample is marked. Fake files only; no internet is used.
// Usage: node scripts/ui_check_library.mjs <screenshot-dir>   (app on http://127.0.0.1:8000, TEACHING_ROOT = dev-data)
import { execFileSync, spawn } from 'node:child_process'
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

const [shots = join(tmpdir(), 'lessons-ui-library')] = process.argv.slice(2)
const BASE = 'http://127.0.0.1:8000'
mkdirSync(shots, { recursive: true })
const py = (...args) => execFileSync('.venv\\Scripts\\python', ['scripts\\phase6_seed.py', ...args], { encoding: 'utf8' }).trim()
const EDGE = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(existsSync)
const PORT = 9337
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

const book = Number(py('book'))
check('fake textbook added', book > 0)
check('library lists it', await go('/library', `/Fake Statics/.test(document.body.textContent)`))
check('it is indexed by the worker', await waitFor(`/ready/.test(document.querySelector('tbody')?.textContent || '')`, 60000))
check('it starts private', await run(`/private/.test(document.querySelector('tbody').textContent)`))
await shot('1-library')

check('file screen loads', await go(`/library/${book}`, `document.querySelectorAll('tbody tr').length > 30`))
check('front matter is roman, then page 1 is PDF page 7', await run(`(() => {
  const rows = [...document.querySelectorAll('tbody tr')].map(r => [...r.cells].map(c => c.textContent.trim()))
  return rows[0][1] === 'i' && rows[5][1] === 'vi' && rows[6][0] === '7' && rows[6][1] === '1' })()`))
await run(`[...document.querySelectorAll('tbody tr')][8].querySelector('button').click()`)
check('a page shows its image and text', await waitFor(`document.querySelector('img.figure')?.complete && document.querySelector('img.figure').naturalWidth > 0 && /parallelogram/.test($text())`))
await shot('2-file')

const lessons = py('lessons', '3').split(' ').map(Number)
check('seeded three lessons with claims', lessons.length === 3)
for (const [i, id] of lessons.entries()) {
  check(`lesson ${i + 1}: book pages screen loads`, await go(`/lessons/${id}/pages`, `/Find pages/.test(document.body.textContent)`))
  if (i === 0) await shot('3-before')
  await run(`$click('Find pages')`)
  check(`lesson ${i + 1}: suggestions found`, await waitFor(`/Suggestions ready/.test($text())`))
  check(`lesson ${i + 1}: page image beside the claim`, await waitFor(`[...document.querySelectorAll('img.figure')].some(x => x.complete && x.naturalWidth > 0)`))
  check(`lesson ${i + 1}: the zebra claim stays flagged`, await run(`/No page found yet/.test($text())`))
  if (i === 0) {
    check('friction claim\'s first page is printed p. 26', await run(`[...document.querySelectorAll('.panel')].find(p => /static friction/.test(p.querySelector('h2')?.textContent || '')).querySelector('.choices button').textContent.includes('p. 26')`))
    await shot('4-suggested')
  }
  const n = await run(`(async () => { let n = 0
    for (const panel of [...document.querySelectorAll('.panel')]) {
      const b = [...panel.querySelectorAll('.rowbuttons button')].find(x => x.textContent.trim() === 'Accept')
      if (b && !b.disabled) { b.click(); n++; await new Promise(r => setTimeout(r, 400)) } }
    return n })()`)
  check(`lesson ${i + 1}: accepted the first page of ${n} claims`, n >= 5)
  await waitFor(`/${n} pages accepted/.test($text())`)
  await run(`$click('Add accepted pages')`)
  check(`lesson ${i + 1}: See also saved into spec v2`, await waitFor(`/Saved spec v2 with ${n} See also/.test($text())`))
  if (i === 0) await shot('5-applied')
}

check('citation check loads', await go('/citation-check', `/[0-9]+ accepted citations ·/.test(document.body.textContent)`))
const sampled = await run(`document.querySelectorAll('section > .panel').length`)
check(`sample has ${sampled} citations (target 20)`, sampled === 20 || (sampled > 0 && /full sample/.test(await run('$text()'))))
await run(`[...document.querySelectorAll('section > .panel')][0].querySelector('.rowbuttons button').click()`)
check('marking one Right is counted', await waitFor(`/1 right/.test($text())`))
await shot('6-citation-check')

ws.close()
edge.kill()
console.log(results.every(Boolean) ? 'RESULT: PASS' : 'RESULT: FAIL')
process.exit(results.every(Boolean) ? 0 : 1)
