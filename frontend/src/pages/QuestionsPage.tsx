// Conceptual questions: draft them for a lesson with the offline model, then keep or reject each one.
import { useCallback, useEffect, useRef, useState } from 'react'
import { ApiError, api, type Job } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad } from '../common.tsx'
import { JobStatus, useJob } from '../jobs.tsx'
import { Link } from '../router.tsx'

type Question = {
  id: number
  lesson_id: number
  stem: string
  choices: string[]
  proposed: number
  why: string
  answer: number | null
  status: 'draft' | 'kept' | 'rejected'
  reason: string
  label: string
  model: string
}
type Stats = {
  total: number
  rated: number
  kept: number
  rejected: number
  key_changed: number
  share_kept: number | null
  reasons: Record<string, number>
  target: number
}
type Ollama = { model: string; ready: boolean }

const REASONS = ['wrong key', 'two right answers', 'unclear', 'too easy', 'off topic', 'not conceptual', 'duplicate']
const LETTERS = ['A', 'B', 'C', 'D']

function OllamaWarning({ o }: { o: Ollama }) {
  if (o.ready) return null
  return (
    <p className="warn" role="note">
      Ollama is not answering, or <code>{o.model}</code> is not downloaded. Open Ollama from the Start menu, then reload.
    </p>
  )
}

type LessonData = {
  lesson: { id: number; week: number; title: string; label: string; course_id: number; course: string; has_text: boolean }
  questions: Question[]
  job: Job | null
  ollama: Ollama
}

export function LessonQuestionsPage({ lessonId }: { lessonId: number }) {
  const load = useLoad<LessonData>(`lessons/${lessonId}/questions`)
  const run = useJob(load.data?.job ?? undefined, load.reload)
  const [count, setCount] = useState(10)
  const d = load.data
  const count_ = (status: Question['status']) => d?.questions.filter((q) => q.status === status).length ?? 0
  const counts = d ? { draft: count_('draft'), kept: count_('kept'), rejected: count_('rejected') } : null
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/">Courses</Link>
        {d && (
          <>
            {' › '}
            <Link href={`/courses/${d.lesson.course_id}`}>{d.lesson.course}</Link>
            {' › '}
            <Link href={`/lessons/${d.lesson.id}`}>Week {d.lesson.week}</Link>
          </>
        )}
      </nav>
      {load.loading && !d && <Loading what="the questions" />}
      <ErrorBox error={load.error} title="Could not load the questions." />
      {d && counts && (
        <>
          <h1>Conceptual questions: {d.lesson.title}</h1>
          <p className="muted">
            The offline model ({d.ollama.model}, on this PC) writes them from this lesson's slides. It only proposes each key; a question is
            usable once you keep it with the key you confirm.
          </p>
          <OllamaWarning o={d.ollama} />
          {d.lesson.label === 'no_ai' ? (
            <p className="warn">This lesson is labelled no_ai, so no AI may read it.</p>
          ) : !d.lesson.has_text ? (
            <p className="empty">This lesson has no slides or outline yet to write questions from.</p>
          ) : (
            <div className="buttons">
              <label>
                How many{' '}
                <select value={count} onChange={(e) => setCount(Number(e.target.value))}>
                  {[5, 10, 20].map((n) => (
                    <option key={n}>{n}</option>
                  ))}
                </select>
              </label>
              <button type="button" className="primary" disabled={run.active || !d.ollama.ready}
                onClick={() => run.start(`lessons/${lessonId}/questions`, { count })}>
                {run.active ? 'Drafting…' : 'Draft questions'}
              </button>
              {counts.draft > 0 && (
                <Link className="button" href={`/lessons/${lessonId}/rate`}>
                  Rate {counts.draft} draft{counts.draft === 1 ? '' : 's'}
                </Link>
              )}
            </div>
          )}
          <JobStatus job={run.job} waitedLong={run.waitedLong} runningText="The offline model is writing questions (about 25 s per 5)…" />
          <ErrorBox error={run.error} />
          <p className="muted">
            {d.questions.length} questions · {counts.kept} kept · {counts.rejected} rejected · {counts.draft} to rate
          </p>
          {d.questions.length === 0 ? (
            <p className="empty">No questions yet.</p>
          ) : (
            <ol className="qlist">
              {d.questions.map((q) => (
                <li key={q.id}>
                  <span className={`tag ${q.status === 'kept' ? 'ok' : q.status === 'rejected' ? 'bad' : 'note'}`}>{q.status}</span>
                  {q.reason && <span className="muted"> ({q.reason})</span>} {q.stem}
                  {q.status === 'kept' && q.answer !== null && (
                    <span className="muted">
                      {' '}
                      Key: {LETTERS[q.answer]}. {q.choices[q.answer]}
                    </span>
                  )}
                </li>
              ))}
            </ol>
          )}
        </>
      )}
    </section>
  )
}

type RateData = {
  next: (Question & { lesson_title: string; course: string; week: number }) | null
  last: Question | null
  left: number
  stats: Stats
  lessons: { id: number; title: string; course: string; week: number; drafts: number; kept: number; total: number }[]
  ollama: Ollama
}

export function RatePage({ lessonId }: { lessonId?: number }) {
  const path = lessonId ? `questions/rate?lesson=${lessonId}` : 'questions/rate'
  const load = useLoad<RateData>(path)
  const [choice, setChoice] = useState<number | null>(null)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const heading = useRef<HTMLHeadingElement>(null)
  const d = load.data
  const q = d?.next ?? null

  useEffect(() => {
    setChoice(q ? q.proposed : null)
    if (q) heading.current?.focus()
  }, [q])

  const decide = useCallback(
    async (id: number, body: Record<string, unknown>) => {
      setBusy(true)
      setError(null)
      try {
        await api(`questions/${id}`, { method: 'PUT', json: body })
        await load.reload()
      } catch (e) {
        setError(asError(e))
      } finally {
        setBusy(false)
      }
    },
    [load],
  )

  useEffect(() => {
    function onKey(e: KeyboardEvent) {
      if (!q || busy || e.ctrlKey || e.metaKey || e.altKey) return
      const t = e.target as HTMLElement
      if (t.tagName === 'INPUT' && (t as HTMLInputElement).type !== 'radio') return
      if (t.tagName === 'SELECT' || t.tagName === 'TEXTAREA') return
      const k = e.key.toLowerCase()
      if (['1', '2', '3', '4'].includes(k)) setChoice(Number(k) - 1)
      else if (['a', 'b', 'c', 'd'].includes(k)) setChoice(LETTERS.indexOf(k.toUpperCase()))
      else if (k === 'k' && choice !== null) void decide(q.id, { status: 'kept', answer: choice })
      else return
      e.preventDefault()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [q, busy, choice, decide])

  const s = d?.stats
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        {lessonId ? <Link href={`/lessons/${lessonId}/questions`}>Lesson questions</Link> : <Link href="/">Courses</Link>}
      </nav>
      <h1>Rate conceptual questions</h1>
      {load.loading && !d && <Loading what="the next question" />}
      <ErrorBox error={load.error} title="Could not load the questions." />
      {d && s && (
        <>
          <p aria-live="polite">
            <strong>
              Rated {s.rated} of {s.target}
            </strong>{' '}
            · kept {s.kept}
            {s.share_kept !== null && ` (${Math.round(s.share_kept * 100)}%)`} · rejected {s.rejected}
            {s.key_changed > 0 && ` · ${s.key_changed} kept after you changed the key`} · {d.left} left to rate
            {Object.keys(s.reasons).length > 0 && (
              <span className="muted">
                {' '}
                · reasons: {Object.entries(s.reasons).map(([r, n]) => `${r} ${n}`).join(', ')}
              </span>
            )}
          </p>
          <ErrorBox error={error} />
          {q ? (
            <div className="panel rate">
              <p className="muted">
                {q.course} · week {q.week}: {q.lesson_title} · <span className="tag">{q.label}</span> · {q.model}
              </p>
              <h2 tabIndex={-1} ref={heading}>
                {q.stem}
              </h2>
              <fieldset>
                <legend className="sr-only">Choose the right answer</legend>
                {q.choices.map((c, i) => (
                  <label key={i} className={`choice${choice === i ? ' picked' : ''}`}>
                    <input type="radio" name="answer" checked={choice === i} onChange={() => setChoice(i)} />
                    <span className="mono">{LETTERS[i]}</span> {c}
                    {i === q.proposed && <span className="tag note">model's key</span>}
                  </label>
                ))}
              </fieldset>
              {q.why && <p className="muted">Model's reason: {q.why}</p>}
              <div className="buttons">
                <button type="button" className="primary" disabled={busy || choice === null}
                  onClick={() => choice !== null && decide(q.id, { status: 'kept', answer: choice })}>
                  Keep with answer {choice !== null ? LETTERS[choice] : ''} (K)
                </button>
              </div>
              <div className="buttons" role="group" aria-label="Reject because">
                <span className="muted">Reject because:</span>
                {REASONS.map((r) => (
                  <button type="button" key={r} disabled={busy} onClick={() => decide(q.id, { status: 'rejected', reason: r })}>
                    {r}
                  </button>
                ))}
              </div>
              <p className="muted">Keys: 1–4 or A–D pick the answer, K keeps.</p>
            </div>
          ) : (
            <p className="empty">
              Nothing left to rate{lessonId ? ' in this lesson' : ''}. Draft more from a lesson's page: Lesson › Conceptual questions.
            </p>
          )}
          {d.last && (
            <p className="muted">
              Last: “{d.last.stem.slice(0, 80)}” {d.last.status}
              {d.last.reason && ` (${d.last.reason})`}.{' '}
              <button type="button" className="link" disabled={busy} onClick={() => d.last && decide(d.last.id, { status: 'draft' })}>
                Undo
              </button>
            </p>
          )}
          {d.lessons.length > 0 && (
            <>
              <h2>By lesson</h2>
              <div className="tablewrap">
                <table>
                  <thead>
                    <tr>
                      <th scope="col">Lesson</th>
                      <th scope="col">To rate</th>
                      <th scope="col">Kept</th>
                      <th scope="col">All</th>
                    </tr>
                  </thead>
                  <tbody>
                    {d.lessons.map((l) => (
                      <tr key={l.id}>
                        <td>
                          <Link href={`/lessons/${l.id}/questions`}>
                            {l.course} · week {l.week}: {l.title}
                          </Link>
                        </td>
                        <td className="num">{l.drafts}</td>
                        <td className="num">{l.kept}</td>
                        <td className="num">{l.total}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </>
          )}
        </>
      )}
    </section>
  )
}
