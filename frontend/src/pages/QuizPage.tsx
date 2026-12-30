// A lesson's quiz: choose kept conceptual questions (and signed-off problem types), save them into the lesson
// spec, then build the quiz and its separate key. Also the course's table of specifications.
import { useEffect, useMemo, useState } from 'react'
import { ApiError, api, type Job } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { JobStatus, useJob } from '../jobs.tsx'
import { Link } from '../router.tsx'

type Kept = { id: number; stem: string; choices: string[]; answer: number | null }
type Item = { number: number; kind: 'conceptual' | 'problem'; stem?: string; text?: string; template?: string; points: number; level: string; question_id?: number }
type Template = { id: string; title: string; topic: string; difficulty: string; approved: boolean }
type QuizFile = { id: number; kind: 'quiz' | 'quiz_key' | 'moodle' | 'forms'; version: number; filename: string; state: string; created_at: string; released_at: string | null }
type QuizData = {
  lesson: { id: number; week: number; title: string; label: string; course_id: number; course: string; spec_version: number; has_spec: boolean; minutes: number }
  kept: Kept[]
  items: Item[]
  in_quiz: number[]
  templates: Template[]
  files: QuizFile[]
  job: Job | null
}

export function QuizPage({ lessonId }: { lessonId: number }) {
  const load = useLoad<QuizData>(`lessons/${lessonId}/quiz`)
  const [data, setData] = useState<QuizData | null>(null)
  const d = data ?? load.data
  const reload = async () => {
    setData(await api<QuizData>(`lessons/${lessonId}/quiz`))
  }
  const run = useJob(d?.job ?? undefined, reload)
  const [picked, setPicked] = useState<Set<number>>(new Set())
  const [problems, setProblems] = useState<Record<string, number>>({})
  const [pc, setPc] = useState(1)
  const [pp, setPp] = useState(5)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  const [note, setNote] = useState('')
  const [reword, setReword] = useState(true)
  const [releasing, setReleasing] = useState<number | null>(null)

  useEffect(() => {
    if (load.data) setPicked(new Set(load.data.in_quiz.length ? load.data.in_quiz : load.data.kept.map((k) => k.id)))
  }, [load.data])

  async function save() {
    setBusy(true)
    setError(null)
    try {
      const next = await api<QuizData>(`lessons/${lessonId}/quiz`, {
        method: 'PUT',
        json: {
          question_ids: d!.kept.filter((k) => picked.has(k.id)).map((k) => k.id),
          problems: Object.entries(problems).filter(([, n]) => n > 0).map(([template, count]) => ({ template, count })),
          points_conceptual: pc,
          points_problem: pp,
        },
      })
      setData(next)
      setNote(`Saved into lesson spec v${next.lesson.spec_version}: ${next.items.length} items.`)
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  const approved = d?.templates.filter((t) => t.approved) ?? []
  const total = d ? d.items.reduce((s, x) => s + x.points, 0) : 0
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
      {load.loading && !d && <Loading what="the quiz" />}
      <ErrorBox error={load.error} title="Could not load the quiz." />
      {d && (
        <>
          <h1>Quiz: {d.lesson.title}</h1>
          <p className="muted">
            {d.lesson.minutes} minutes. Items are saved into the lesson spec, then the quiz and a separate key are built from it into the lesson
            folder. Only questions you kept, with the key you confirmed, can be used.
          </p>
          {!d.lesson.has_spec && <p className="warn">This lesson has no spec yet.</p>}
          <div className="panel">
            <h2>Conceptual questions you kept ({d.kept.length})</h2>
            {d.kept.length === 0 ? (
              <p className="empty">
                None kept yet. <Link href={`/lessons/${lessonId}/questions`}>Draft and rate questions</Link> first.
              </p>
            ) : (
              <ul className="plain">
                {d.kept.map((k) => (
                  <li key={k.id}>
                    <label className="check">
                      <input type="checkbox" checked={picked.has(k.id)}
                        onChange={(e) => {
                          const next = new Set(picked)
                          if (e.target.checked) next.add(k.id)
                          else next.delete(k.id)
                          setPicked(next)
                        }} />
                      <span>
                        {k.stem} <span className="muted">Key: {k.answer !== null ? k.choices[k.answer] : '?'}</span>
                      </span>
                    </label>
                  </li>
                ))}
              </ul>
            )}
            <h2>Problems (signed-off types only)</h2>
            {approved.length === 0 ? (
              <p className="muted">
                No problem type is signed off yet. <Link href="/templates">Problem templates</Link>
              </p>
            ) : (
              <div className="fields">
                {approved.map((t) => (
                  <label key={t.id}>
                    {t.title} <span className="muted">({t.difficulty})</span>
                    <input type="number" min={0} max={5} value={problems[t.id] ?? 0}
                      onChange={(e) => setProblems({ ...problems, [t.id]: Number(e.target.value) })} />
                  </label>
                ))}
              </div>
            )}
            <div className="fields">
              <label>
                Points per conceptual question
                <input type="number" min={0.5} max={20} step={0.5} value={pc} onChange={(e) => setPc(Number(e.target.value))} />
              </label>
              <label>
                Points per problem
                <input type="number" min={0.5} max={50} step={0.5} value={pp} onChange={(e) => setPp(Number(e.target.value))} />
              </label>
            </div>
            <div className="buttons">
              <button type="button" className="primary" disabled={busy || !d.lesson.has_spec} onClick={save}>
                Save quiz items to the spec
              </button>
            </div>
            {note && (
              <p className="okline" role="status">
                {note}
              </p>
            )}
            <ErrorBox error={error} />
          </div>
          <h2>In the spec now ({d.items.length} items, {total} points)</h2>
          {d.items.length === 0 ? (
            <p className="empty">No quiz items saved yet.</p>
          ) : (
            <ol className="qlist">
              {d.items.map((x) => (
                <li key={x.number}>
                  <span className="tag">{x.level}</span> {x.kind === 'conceptual' ? x.stem : `${x.text}`}{' '}
                  <span className="muted">({x.points} pt)</span>
                </li>
              ))}
            </ol>
          )}
          {d.items.some((x) => x.kind === 'problem') && (
            <label className="check">
              <input type="checkbox" checked={reword} onChange={(e) => setReword(e.target.checked)} />
              <span>
                Reword the problem text with the offline model. Code rejects any change to a number, unit, label or
                given, and then the original text is printed.
              </span>
            </label>
          )}
          <div className="buttons">
            <button type="button" className="primary" disabled={run.active || d.items.length === 0}
              onClick={() => run.start(`lessons/${lessonId}/quiz/build`, { reword })}>
              {run.active ? 'Building…' : 'Build quiz and key'}
            </button>
          </div>
          <JobStatus job={run.job} waitedLong={run.waitedLong} runningText="Writing the quiz and its key, then checking the key from the files…" />
          <ErrorBox error={run.error} />
          {d.files.length > 0 && (
            <div className="tablewrap">
              <table>
                <thead>
                  <tr>
                    <th scope="col">File</th>
                    <th scope="col">Built</th>
                    <th scope="col">State</th>
                    <th scope="col">
                      <span className="sr-only">Actions</span>
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {d.files.map((f) => (
                    <tr key={f.id}>
                      <td>{f.filename}</td>
                      <td>{when(f.created_at)}</td>
                      <td>
                        <span className="tag">{f.state === 'unchanged' ? 'as built' : f.state}</span>
                      </td>
                      <td className="rowbuttons">
                        <button type="button" onClick={() => api(`outputs/${f.id}/open`, { json: {} }).catch((e) => setError(asError(e)))}>
                          Open
                        </button>
                        <a className="button" href={`/api/outputs/${f.id}/download`}>
                          Download
                        </a>
                        {f.kind === 'quiz' && !f.released_at && (
                          <button type="button" onClick={() => setReleasing(f.id)}>
                            OK to release…
                          </button>
                        )}
                        {f.kind === 'quiz' && f.released_at && <span className="tag">released</span>}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          {d.files.some((f) => f.kind === 'moodle') && (
            <p className="muted">
              Moodle: in the course, Question bank, Import, choose Moodle XML, tick “Get category from file”, and upload
              the Moodle file. Problem parts are typed numbers, marked right within 1%.
            </p>
          )}
          {releasing !== null && (
            <ReleasePanel
              fileId={releasing}
              onClose={() => setReleasing(null)}
              onDone={async (msg) => {
                setReleasing(null)
                setNote(msg)
                await reload()
              }}
            />
          )}
        </>
      )}
    </section>
  )
}

type ReleaseItem = { title: string; choices: string[]; answer: number; points: number; has_figure: boolean; imageText?: string }

function ReleasePanel({ fileId, onClose, onDone }: { fileId: number; onClose: () => void; onDone: (msg: string) => void }) {
  const load = useLoad<{ quiz: string; items: ReleaseItem[] }>(`quiz-files/${fileId}/release`)
  const [ok, setOk] = useState(false)
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  async function release() {
    setBusy(true)
    setError(null)
    try {
      const r = await api<{ message: string }>(`quiz-files/${fileId}/release`, { json: { confirm: true } })
      onDone(r.message)
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }
  return (
    <div className="panel" role="region" aria-label="Release for Google Forms">
      <h2>OK to release {load.data?.quiz ?? ''} for Google Forms?</h2>
      <p>
        This is the only way a quiz leaves the PC. Everything below, with the right answers, goes into a script in the
        lesson folder. You paste it at script.google.com and run it; the app itself sends nothing.
      </p>
      {load.loading && <Loading what="the release" />}
      <ErrorBox error={load.error} title="This quiz cannot be released as it is." />
      {load.data && (
        <ul className="plain qlist">
          {load.data.items.map((q, i) => (
            <li key={i}>
              {q.imageText && <p className="muted">{q.imageText} {q.has_figure ? '(with its figure)' : ''}</p>}
              {q.title} <span className="muted">({q.points} pt)</span>
              <ul className="plain">
                {q.choices.map((c, k) => (
                  <li key={k}>
                    {'ABCD'[k]}. {c} {k === q.answer && <span className="tag">right answer</span>}
                  </li>
                ))}
              </ul>
            </li>
          ))}
        </ul>
      )}
      <label className="check">
        <input type="checkbox" checked={ok} onChange={(e) => setOk(e.target.checked)} />
        <span>I release this quiz: it may leave the PC for Google Forms.</span>
      </label>
      <div className="buttons">
        <button type="button" className="primary" disabled={!ok || busy || !load.data} onClick={release}>
          Release and write the script
        </button>
        <button type="button" onClick={onClose}>
          Cancel
        </button>
      </div>
      <ErrorBox error={error} />
    </div>
  )
}

type TosRow = { lesson_id: number; name: string; hours: number; percent: number; items: number; cells: Record<string, number>; points: number; numbers: Record<string, string>; kept_questions: number }
type TosTable = { rows: TosRow[]; columns: Record<string, number>; total_items: number; total_hours: number; total_points: number; points_each: number; approved_problem_types: Record<string, string[]> }
type TosData = {
  course: { id: number; name: string; term: string }
  lessons: { id: number; week: number; title: string; hours: number; kept_questions: number }[]
  saved: { id: number; name: string; topics: { lesson_id: number; hours: number }[]; total_items: number; total_points: number; split: Record<string, number>; files: { version: number; filename: string }[] }[]
  default_split: Record<string, number>
}
const LEVELS = ['easy', 'average', 'difficult'] as const

export function TosPage({ courseId }: { courseId: number }) {
  const load = useLoad<TosData>(`courses/${courseId}/tos`)
  const d = load.data
  const [name, setName] = useState('Midterm')
  const [hours, setHours] = useState<Record<number, number>>({})
  const [items, setItems] = useState(50)
  const [points, setPoints] = useState(100)
  const [split, setSplit] = useState<Record<string, number>>({ easy: 30, average: 50, difficult: 20 })
  const [table, setTable] = useState<TosTable | null>(null)
  const [error, setError] = useState<ApiError | null>(null)
  const [note, setNote] = useState('')

  useEffect(() => {
    if (!d) return
    setHours(Object.fromEntries(d.lessons.map((l) => [l.id, l.hours])))
    setSplit(d.default_split)
  }, [d])

  function loadSaved(id: number) {
    const s = d?.saved.find((x) => x.id === id)
    if (!s) return
    setName(s.name)
    setItems(s.total_items)
    setPoints(s.total_points)
    setSplit(s.split)
    setHours(Object.fromEntries(d!.lessons.map((l) => [l.id, s.topics.find((t) => t.lesson_id === l.id)?.hours ?? 0])))
  }

  const body = useMemo(
    () => ({
      name,
      total_items: items,
      total_points: points,
      ...split,
      topics: Object.entries(hours).filter(([, h]) => h > 0).map(([id, h]) => ({ lesson_id: Number(id), hours: h })),
    }),
    [name, items, points, split, hours],
  )

  useEffect(() => {
    if (!d || body.topics.length === 0) {
      setTable(null)
      return
    }
    const t = window.setTimeout(async () => {
      try {
        setError(null)
        setTable((await api<{ table: TosTable }>(`courses/${courseId}/tos/fill`, { json: body })).table)
      } catch (e) {
        setTable(null)
        setError(asError(e))
      }
    }, 250)
    return () => window.clearTimeout(t)
  }, [body, courseId, d])

  async function save() {
    try {
      setError(null)
      const r = await api<{ filename: string }>(`courses/${courseId}/tos/save`, { json: body })
      setNote(`Saved ${r.filename} in the course's 02 Exams folder.`)
      await load.reload()
    } catch (e) {
      setError(asError(e))
    }
  }

  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/">Courses</Link>
        {d && (
          <>
            {' › '}
            <Link href={`/courses/${d.course.id}`}>{d.course.name}</Link>
          </>
        )}
      </nav>
      <h1>Table of specifications</h1>
      {load.loading && !d && <Loading what="the course" />}
      <ErrorBox error={load.error} />
      {d && (
        <>
          <p className="muted">
            Give each topic its hours (0 leaves it out), the number of items and points, and the share of easy, average and difficult items.
            The table fills itself; every row and column adds up.
          </p>
          {d.saved.length > 0 && (
            <p className="buttons">
              <span className="muted">Open a saved one:</span>
              {d.saved.map((s) => (
                <button type="button" key={s.id} onClick={() => loadSaved(s.id)}>
                  {s.name}
                </button>
              ))}
            </p>
          )}
          <div className="fields">
            <label>
              Name (used in the file name)
              <input value={name} maxLength={80} onChange={(e) => setName(e.target.value)} />
            </label>
            <label>
              Items
              <input type="number" min={1} max={300} value={items} onChange={(e) => setItems(Number(e.target.value))} />
            </label>
            <label>
              Points
              <input type="number" min={1} max={1000} value={points} onChange={(e) => setPoints(Number(e.target.value))} />
            </label>
            {LEVELS.map((lv) => (
              <label key={lv}>
                {lv[0].toUpperCase() + lv.slice(1)} %
                <input type="number" min={0} max={100} value={split[lv]} onChange={(e) => setSplit({ ...split, [lv]: Number(e.target.value) })} />
              </label>
            ))}
          </div>
          <div className="tablewrap">
            <table>
              <caption className="sr-only">Topics, hours and the filled table</caption>
              <thead>
                <tr>
                  <th scope="col">Topic</th>
                  <th scope="col">Hours</th>
                  <th scope="col">%</th>
                  <th scope="col">Items</th>
                  <th scope="col">Easy</th>
                  <th scope="col">Average</th>
                  <th scope="col">Difficult</th>
                  <th scope="col">Points</th>
                  <th scope="col">Item numbers</th>
                  <th scope="col">Kept questions</th>
                </tr>
              </thead>
              <tbody>
                {d.lessons.map((l) => {
                  const r = table?.rows.find((x) => x.lesson_id === l.id)
                  const short = r && r.cells.easy > l.kept_questions
                  return (
                    <tr key={l.id}>
                      <td>
                        Week {l.week}: {l.title}
                      </td>
                      <td>
                        <input type="number" aria-label={`Hours for week ${l.week}`} min={0} max={200} step={0.5} style={{ width: '5rem' }}
                          value={hours[l.id] ?? 0} onChange={(e) => setHours({ ...hours, [l.id]: Number(e.target.value) })} />
                      </td>
                      <td className="num">{r?.percent ?? ''}</td>
                      <td className="num">{r?.items ?? ''}</td>
                      <td className="num">{r?.cells.easy ?? ''}</td>
                      <td className="num">{r?.cells.average ?? ''}</td>
                      <td className="num">{r?.cells.difficult ?? ''}</td>
                      <td className="num">{r?.points ?? ''}</td>
                      <td className="muted">{r ? LEVELS.filter((lv) => r.numbers[lv]).map((lv) => `${lv[0].toUpperCase()} ${r.numbers[lv]}`).join('; ') : ''}</td>
                      <td className="num">
                        {l.kept_questions}
                        {short && <span className="tag bad">short</span>}
                      </td>
                    </tr>
                  )
                })}
              </tbody>
              {table && (
                <tfoot>
                  <tr>
                    <th scope="row">Total</th>
                    <td className="num">{table.total_hours}</td>
                    <td className="num">100</td>
                    <td className="num">{table.total_items}</td>
                    <td className="num">{table.columns.easy}</td>
                    <td className="num">{table.columns.average}</td>
                    <td className="num">{table.columns.difficult}</td>
                    <td className="num">{table.total_points}</td>
                    <td colSpan={2} className="muted">
                      {table.points_each} points each
                    </td>
                  </tr>
                </tfoot>
              )}
            </table>
          </div>
          {table && (
            <p className="muted">
              “Short” means fewer kept conceptual questions than easy items for that topic. Signed-off problem types — average:{' '}
              {table.approved_problem_types.average.join(', ') || 'none'}; difficult: {table.approved_problem_types.difficult.join(', ') || 'none'}.
            </p>
          )}
          <ErrorBox error={error} />
          <div className="buttons">
            <button type="button" className="primary" disabled={!table || !name.trim()} onClick={save}>
              Save as Word
            </button>
          </div>
          {note && (
            <p className="okline" role="status">
              {note}
            </p>
          )}
        </>
      )}
    </section>
  )
}
