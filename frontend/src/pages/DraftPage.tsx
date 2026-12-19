import { useEffect, useState } from 'react'
import { api, type ApiError } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link } from '../router.tsx'
import { lines } from './SyllabusPage.tsx'

export type Source = {
  id: number
  url: string
  domain: string
  title: string
  publisher: string
  licence: string
  licence_note: string
  credit: string
  noncommercial: boolean
  label: string
  excerpt: string
  retrieved_at: string
}
type Point = { text: string; eq: string; claim: string | null }
type DraftSlide = {
  id: string
  part: number
  title: string
  subtopic: string
  points: Point[]
  discuss: string
  ask: string
  simply: string
  diagram: string
  keep: boolean
}
type Claim = { id: string; text: string; source_ids: number[]; dropped_sources: number; status: 'pending' | 'accepted' | 'rejected' }
type DraftData = { slides: DraftSlide[]; claims: Claim[]; summary: string[] }
type Draft = {
  id: number
  status: 'drafting' | 'waiting' | 'ready' | 'approved' | 'failed'
  message: string
  requests_used: number
  max_requests: number
  parts_done: number
  parts_total: number
  data: DraftData
  flags: { where: string; text: string }[]
  revision: number
  sources: Source[]
  created_at: string
  approved_at: string | null
  spec_version: number
}
export type Budget = {
  gemini_used_today: number
  gemini_daily_limit: number
  tavily_used_month: number
  tavily_monthly_limit: number
  gemini_key_set: boolean
  tavily_key_set: boolean
  rate_limit_page: string
}
type Page = {
  lesson: { id: number; week: number; title: string; course_id: number; for_sale: boolean; spec_version: number }
  release: { outline: string; released: boolean; items: { field: string; text: string }[]; search_domains: string[]; models: string[] }
  draft: Draft | null
  job: { id: number; status: string; run_after: string | null; error: string } | null
  budget: Budget
}

export function BudgetLine({ b }: { b: Budget }) {
  return (
    <p className="muted">
      Gemini today: {b.gemini_used_today} of {b.gemini_daily_limit} requests · Tavily this month: {b.tavily_used_month} of{' '}
      {b.tavily_monthly_limit} searches · Keys in .env: Gemini {b.gemini_key_set ? 'set' : <span className="warn">missing</span>},
      Tavily {b.tavily_key_set ? 'set' : <span className="warn">missing</span>} ·{' '}
      <a href={b.rate_limit_page} target="_blank" rel="noreferrer">
        your real Gemini limits (AI Studio)
      </a>
    </p>
  )
}

export default function DraftPage({ lessonId }: { lessonId: number }) {
  const loaded = useLoad<Page>(`lessons/${lessonId}/draft`)
  const [page, setPage] = useState<Page | null>(null)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  useEffect(() => {
    if (loaded.data) setPage(loaded.data)
  }, [loaded.data])

  const active = page?.job && ['queued', 'running', 'waiting'].includes(page.job.status)
  const waiting = page?.job?.status === 'waiting'
  useEffect(() => {
    if (!active) return
    const t = window.setInterval(async () => {
      try {
        setPage(await api<Page>(`lessons/${lessonId}/draft`))
      } catch {
        /* keep the last state; the next tick tries again */
      }
    }, waiting ? 30000 : 3000)
    return () => window.clearInterval(t)
  }, [active, waiting, lessonId])

  async function call(path: string, init: { method?: string; json?: unknown }) {
    setBusy(true)
    setError(null)
    try {
      setPage(await api<Page>(path, init))
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  const p = page
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        {p && (
          <>
            <Link href={`/courses/${p.lesson.course_id}`}>Course</Link>
            {' › '}
            <Link href={`/lessons/${p.lesson.id}`}>
              Week {p.lesson.week}: {p.lesson.title}
            </Link>
          </>
        )}
      </nav>
      <h1>Lesson draft review</h1>
      {loaded.loading && !p && <Loading what="the draft" />}
      <ErrorBox error={loaded.error} title="Could not load the draft." />
      {p && (
        <>
          <BudgetLine b={p.budget} />
          <Release page={p} busy={busy} call={call} />
          <div>
            <h2>Draft</h2>
            <label className="check">
              <input type="checkbox" checked={p.lesson.for_sale} disabled={busy}
                onChange={(e) => call(`lessons/${p.lesson.id}/for-sale`, { json: { for_sale: e.target.checked } })} />
              I mean to sell this lesson (warn me about non-commercial sources)
            </label>
            <div className="buttons">
              <button type="button" className="primary" disabled={!p.release.released || !!active || busy}
                onClick={() => call(`lessons/${p.lesson.id}/draft`, { json: {} })}>
                {active ? 'Drafting…' : p.draft ? 'Draft again' : 'Draft with Gemini'}
              </button>
            </div>
            {!p.release.released && <p className="muted">Release the outline above to start a draft.</p>}
            <ErrorBox error={error} title="That did not work." />
            {p.draft && <Status draft={p.draft} job={p.job} />}
          </div>
          {p.draft && (p.draft.status === 'ready' || p.draft.status === 'approved') && (
            <Review key={`${p.draft.id}-${p.draft.revision}-${p.draft.status}`} page={p} draft={p.draft} onPage={setPage} />
          )}
        </>
      )}
    </section>
  )
}

function Release({ page, busy, call }: { page: Page; busy: boolean; call: (path: string, init: { method?: string; json?: unknown }) => void }) {
  const [ok, setOk] = useState(false)
  const r = page.release
  const id = page.lesson.id
  return (
    <div className="panel">
      <h2>What leaves this PC</h2>
      {r.outline !== 'approved' ? (
        <p className="empty">
          The outline is {r.outline === 'none' ? 'missing' : r.outline}.{' '}
          <Link href={`/courses/${page.lesson.course_id}/outlines`}>Approve it in Outline review</Link> first.
        </p>
      ) : (
        <>
          <p>
            Only these texts from your outline go out: to Tavily (the topic, to search {r.search_domains.join(', ')}) and to Google
            Gemini ({r.models.join(', then ')}). Nothing else from your files is sent.
          </p>
          <table className="itemgrid">
            <caption className="sr-only">Texts that would be sent</caption>
            <thead>
              <tr>
                <th scope="col">Field</th>
                <th scope="col">Text, exactly as sent</th>
              </tr>
            </thead>
            <tbody>
              {r.items.map((i, n) => (
                <tr key={n}>
                  <td>{i.field}</td>
                  <td>{i.text}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <p className="warn">
            Google's free tier may use what you send to improve its products, and people at Google may read it.
          </p>
          {r.released ? (
            <div className="buttons">
              <span className="okline">Released for sending.</span>
              <button type="button" disabled={busy} onClick={() => call(`lessons/${id}/release`, { method: 'DELETE' })}>
                Take back
              </button>
            </div>
          ) : (
            <div className="buttons">
              <label className="check">
                <input type="checkbox" checked={ok} onChange={(e) => setOk(e.target.checked)} />
                OK to send these texts
              </label>
              <button type="button" disabled={!ok || busy} onClick={() => call(`lessons/${id}/release`, { json: { ok_to_send: true } })}>
                Release
              </button>
            </div>
          )}
        </>
      )}
    </div>
  )
}

function Status({ draft, job }: { draft: Draft; job: Page['job'] }) {
  const parts = `part ${Math.min(draft.parts_done + 1, draft.parts_total)} of ${draft.parts_total}`
  return (
    <div role="status">
      {draft.status === 'drafting' && <p className="muted">Drafting {parts}…</p>}
      {draft.status === 'waiting' && (
        <p className="warn">
          {draft.message || 'Waiting for the quota.'} {job?.run_after && `It starts again after ${when(job.run_after)}.`}
        </p>
      )}
      {draft.status === 'failed' && <p className="warn">The draft stopped: {draft.message}</p>}
      <p className="muted">
        Gemini requests for this draft: {draft.requests_used} of {draft.max_requests} · {draft.parts_done} of {draft.parts_total} parts
        done · started {when(draft.created_at)}
      </p>
    </div>
  )
}

function Review({ page, draft, onPage }: { page: Page; draft: Draft; onPage: (p: Page) => void }) {
  const [data, setData] = useState<DraftData>(draft.data)
  const [dirty, setDirty] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const approved = draft.status === 'approved'
  const pending = data.claims.filter((c) => c.status === 'pending').length
  const sources = new Map(draft.sources.map((s) => [s.id, s]))
  const flagsFor = (where: string) => draft.flags.filter((f) => f.where === where)

  function change(next: DraftData) {
    setData(next)
    setDirty(true)
  }
  const setSlide = (i: number, s: Partial<DraftSlide>) => change({ ...data, slides: data.slides.map((x, j) => (j === i ? { ...x, ...s } : x)) })
  const setPoint = (i: number, k: number, pt: Partial<Point>) =>
    setSlide(i, { points: data.slides[i].points.map((x, j) => (j === k ? { ...x, ...pt } : x)) })
  const setClaim = (i: number, c: Partial<Claim>) => change({ ...data, claims: data.claims.map((x, j) => (j === i ? { ...x, ...c } : x)) })

  async function run(path: string, init: { method?: string; json?: unknown }) {
    setBusy(true)
    setError(null)
    try {
      onPage(await api<Page>(path, init))
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }
  const save = () => run(`drafts/${draft.id}`, { method: 'PUT', json: { revision: draft.revision, data } })

  return (
    <div>
      {approved && (
        <p className="okline">
          Approved {when(draft.approved_at)}: lesson spec v{draft.spec_version} was made.{' '}
          <Link href={`/lessons/${page.lesson.id}`}>Build the slides on the lesson page.</Link>
        </p>
      )}
      <h2>Checks</h2>
      <ul className="flags">
        {draft.flags.map((f, n) => (
          <li key={n}>
            {f.where === 'lesson' ? '' : <strong>{f.where}: </strong>}
            {f.text}
          </li>
        ))}
      </ul>

      <h2>Claims</h2>
      <p className="muted">
        Accept a claim only if it is right. A rejected claim's points are left out of the slides. Sources are suggestions from search;
        none is checked page by page yet.
      </p>
      <div className="buttons">
        <button type="button" disabled={approved || pending === 0}
          onClick={() => change({ ...data, claims: data.claims.map((c) => (c.status === 'pending' ? { ...c, status: 'accepted' } : c)) })}>
          Accept the {pending} unchecked
        </button>
      </div>
      <table className="itemgrid">
        <caption className="sr-only">Claims</caption>
        <thead>
          <tr>
            <th scope="col">Id</th>
            <th scope="col">Claim</th>
            <th scope="col">Suggested sources</th>
            <th scope="col">Decision</th>
          </tr>
        </thead>
        <tbody>
          {data.claims.map((c, i) => (
            <tr key={c.id}>
              <td>{c.id}</td>
              <td>
                <textarea rows={2} value={c.text} disabled={approved} aria-label={`Claim ${c.id}`} onChange={(e) => setClaim(i, { text: e.target.value })} />
              </td>
              <td>
                {c.source_ids.length === 0 && <span className="warn">none</span>}
                {c.source_ids.map((sid) => {
                  const s = sources.get(sid)
                  return s ? (
                    <div key={sid}>
                      <a href={s.url} target="_blank" rel="noreferrer">{s.title}</a> <span className="muted">({s.publisher}, {s.licence})</span>
                    </div>
                  ) : null
                })}
              </td>
              <td>
                <select value={c.status} disabled={approved} aria-label={`Decision for ${c.id}`}
                  onChange={(e) => setClaim(i, { status: e.target.value as Claim['status'] })}>
                  <option value="pending">To check</option>
                  <option value="accepted">Accept</option>
                  <option value="rejected">Reject</option>
                </select>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Concept slides</h2>
      <p className="muted">
        {data.slides.filter((s) => s.keep).length} of {data.slides.length} slides kept. Equations are LaTeX. Numbers in a lesson come
        from the problem solvers, never from Gemini.
      </p>
      {data.slides.map((s, i) => (
        <fieldset key={s.id} className="draftslide" disabled={approved}>
          <legend>
            {s.id} · part {s.part}
            {s.subtopic && <span className="muted"> · {s.subtopic}</span>}
          </legend>
          {flagsFor(s.id).map((f, n) => (
            <p key={n} className="warn">{f.text}</p>
          ))}
          <label className="check">
            <input type="checkbox" checked={s.keep} onChange={(e) => setSlide(i, { keep: e.target.checked })} />
            Keep this slide
          </label>
          <label>
            Title
            <input value={s.title} maxLength={120} onChange={(e) => setSlide(i, { title: e.target.value })} />
          </label>
          <table className="itemgrid">
            <caption className="sr-only">Points of slide {s.id}</caption>
            <thead>
              <tr>
                <th scope="col">Point</th>
                <th scope="col">Equation (LaTeX)</th>
                <th scope="col">Claim</th>
              </tr>
            </thead>
            <tbody>
              {s.points.map((pt, k) => (
                <tr key={k}>
                  <td>
                    <input value={pt.text} maxLength={300} aria-label={`Slide ${s.id} point ${k + 1}`} onChange={(e) => setPoint(i, k, { text: e.target.value })} />
                  </td>
                  <td>
                    <input value={pt.eq} maxLength={200} aria-label={`Slide ${s.id} equation ${k + 1}`} onChange={(e) => setPoint(i, k, { eq: e.target.value })} />
                  </td>
                  <td>{pt.claim ?? ''}</td>
                </tr>
              ))}
            </tbody>
          </table>
          <label>
            Discuss
            <input value={s.discuss} maxLength={300} onChange={(e) => setSlide(i, { discuss: e.target.value })} />
          </label>
          <label>
            Ask
            <input value={s.ask} maxLength={300} onChange={(e) => setSlide(i, { ask: e.target.value })} />
          </label>
          <label>
            Simply
            <input value={s.simply} maxLength={300} onChange={(e) => setSlide(i, { simply: e.target.value })} />
          </label>
          <label>
            Diagram idea (goes in the notes)
            <input value={s.diagram} maxLength={300} onChange={(e) => setSlide(i, { diagram: e.target.value })} />
          </label>
        </fieldset>
      ))}

      <h2>Summary points</h2>
      <label>
        One per line
        <textarea rows={Math.max(3, data.summary.length + 1)} value={data.summary.join('\n')} disabled={approved}
          onChange={(e) => change({ ...data, summary: lines(e.target.value) })} />
      </label>

      <h2>Sources found</h2>
      {draft.sources.length === 0 ? (
        <p className="empty">No open sources were found.</p>
      ) : (
        <ul className="history">
          {draft.sources.map((s) => (
            <li key={s.id}>
              <a href={s.url} target="_blank" rel="noreferrer">{s.title}</a> · {s.publisher} · {s.licence}
              {s.noncommercial && <span className="tag bad">non-commercial or unchecked</span>}
              {s.licence_note && <span className="muted"> · {s.licence_note}</span>}
            </li>
          ))}
        </ul>
      )}

      {!approved && (
        <div className="buttons sticky">
          <button type="button" onClick={save} disabled={!dirty || busy}>
            {busy ? 'Saving…' : 'Save changes'}
          </button>
          <button type="button" className="primary" disabled={dirty || busy || pending > 0}
            onClick={() => run(`drafts/${draft.id}/approve`, { json: {} })}>
            Approve draft and make the lesson spec
          </button>
          {dirty && <span className="warn">Unsaved changes</span>}
          {!dirty && pending > 0 && <span className="muted">{pending} claims still to check</span>}
        </div>
      )}
      <ErrorBox error={error} title="That did not work." />
    </div>
  )
}
