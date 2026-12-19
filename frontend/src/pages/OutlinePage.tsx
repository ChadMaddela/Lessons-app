import { useEffect, useState } from 'react'
import { api, type ApiError, type CoursePlan, type OutlineRow, type OutlineState, type SplitPart } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link } from '../router.tsx'
import { lines } from './SyllabusPage.tsx'

type Data = { course: CoursePlan; lessons: OutlineRow[] }

export function OutlineTag({ state }: { state: OutlineState }) {
  if (state === 'none') return <span className="muted">no outline</span>
  if (state === 'draft') return <span className="tag">Draft</span>
  if (state === 'approved') return <span className="tag ok">Approved</span>
  return <span className="tag bad">Changed since approval</span>
}

export default function OutlinePage({ courseId }: { courseId: number }) {
  const loaded = useLoad<Data>(`courses/${courseId}/outlines`)
  const [data, setData] = useState<Data | null>(null)
  const [selected, setSelected] = useState<number | null>(null)
  useEffect(() => {
    if (loaded.data) {
      setData(loaded.data)
      setSelected((s) => s ?? loaded.data?.lessons.find((l) => l.outline)?.id ?? null)
    }
  }, [loaded.data])

  function replace(row: OutlineRow) {
    setData((d) => d && { ...d, lessons: d.lessons.map((l) => (l.id === row.id ? row : l)) })
  }

  const current = data?.lessons.find((l) => l.id === selected) ?? null
  const approved = data?.lessons.filter((l) => l.state === 'approved').length ?? 0
  const withOutline = data?.lessons.filter((l) => l.outline).length ?? 0
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href={`/courses/${courseId}`}>{data?.course.name ?? 'Course'}</Link>
      </nav>
      <h1>Outline review</h1>
      {loaded.loading && !data && <Loading what="the outlines" />}
      <ErrorBox error={loaded.error} title="Could not load the outlines." />
      {data && data.lessons.length === 0 && (
        <p className="empty">
          No lessons yet. <Link href={`/courses/${courseId}/syllabus`}>Approve the syllabus topics</Link> first.
        </p>
      )}
      {data && data.lessons.length > 0 && (
        <>
          <p className="muted">
            {approved} of {withOutline} outlines approved. An approved outline is what the lesson draft will follow.
          </p>
          <div className="editor">
            <ul className="slidelist" aria-label="Lessons">
              {data.lessons.map((l) => (
                <li key={l.id}>
                  <button type="button" className={l.id === selected ? 'current' : ''} aria-current={l.id === selected}
                    onClick={() => setSelected(l.id)}>
                    <span className="slideno">{l.week}</span>
                    {l.title}
                    <span className="layout">
                      <OutlineTag state={l.state} />
                    </span>
                  </button>
                </li>
              ))}
            </ul>
            <div>
              {current && (
                <Editor key={`${current.id}-${current.revision}-${current.state}`} row={current} plan={data.course} onSaved={replace} />
              )}
            </div>
          </div>
        </>
      )}
    </section>
  )
}

function Editor({ row, plan, onSaved }: { row: OutlineRow; plan: CoursePlan; onSaved: (r: OutlineRow) => void }) {
  const o = row.outline
  const [title, setTitle] = useState(row.title)
  const [outcomes, setOutcomes] = useState(o?.outcomes.join('\n') ?? '')
  const [subtopics, setSubtopics] = useState(o?.subtopics.join('\n') ?? '')
  const [problems, setProblems] = useState(o?.problems ?? plan.problems)
  const [sections, setSections] = useState<SplitPart[]>(o?.sections ?? plan.split)
  const [dirty, setDirty] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  const total = sections.reduce((s, p) => s + p.minutes, 0)
  const concept = sections.find((p) => p.part.toLowerCase().startsWith('concept'))
  const subCount = lines(subtopics).length

  function setPart(i: number, change: Partial<SplitPart>) {
    setSections((old) => old.map((p, j) => (j === i ? { ...p, ...change } : p)))
    setDirty(true)
  }

  async function run(path: string, init: { method?: string; json: unknown }) {
    setBusy(true)
    setError(null)
    try {
      onSaved(await api<OutlineRow>(path, init))
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }
  const save = () =>
    run(`lessons/${row.id}/outline`, {
      method: 'PUT',
      json: { title, revision: row.revision, outline: { outcomes: lines(outcomes), subtopics: lines(subtopics), sections, problems } },
    })
  const approve = () => run(`lessons/${row.id}/outline/approve`, { json: { revision: row.revision } })

  return (
    <div className="slideform">
      <h3>
        Week {row.week} <OutlineTag state={row.state} />
      </h3>
      {row.state === 'approved' && <p className="okline">Approved {when(row.approved_at)}.</p>}
      {o?.source && <p className="muted">From {o.source}{o.edited ? ', edited by you' : ''}.</p>}
      {!o && <p className="muted">This lesson has no outline yet; fill one in below.</p>}
      <label>
        Lesson title
        <input value={title} maxLength={200} disabled={row.has_spec}
          onChange={(e) => { setTitle(e.target.value); setDirty(true) }} />
      </label>
      {row.has_spec && <p className="muted">The title stays as in the lesson spec.</p>}
      <label>
        Outcomes (one per line)
        <textarea rows={Math.max(3, outcomes.split('\n').length)} value={outcomes}
          onChange={(e) => { setOutcomes(e.target.value); setDirty(true) }} />
      </label>
      <label>
        Subtopics, in teaching order (one per line)
        <textarea rows={Math.max(4, subtopics.split('\n').length)} value={subtopics}
          onChange={(e) => { setSubtopics(e.target.value); setDirty(true) }} />
      </label>
      {concept && subCount > 0 && (
        <p className="muted">
          About {Math.round(concept.minutes / subCount)} min and {Math.round(concept.slides / subCount)} concept slides per
          subtopic.
        </p>
      )}
      <label className="narrow">
        Worked problems
        <input type="number" min={0} max={20} value={problems}
          onChange={(e) => { setProblems(Number(e.target.value)); setDirty(true) }} />
      </label>
      <table className="itemgrid">
        <caption className="sr-only">Minutes per part</caption>
        <thead>
          <tr>
            <th scope="col">Part</th>
            <th scope="col">Minutes</th>
            <th scope="col">Slides</th>
          </tr>
        </thead>
        <tbody>
          {sections.map((p, i) => (
            <tr key={p.part}>
              <td>{p.part}</td>
              <td>
                <input type="number" min={0} max={600} value={p.minutes} aria-label={`${p.part} minutes`}
                  onChange={(e) => setPart(i, { minutes: Number(e.target.value) })} />
              </td>
              <td>
                <input type="number" min={0} max={80} value={p.slides} aria-label={`${p.part} slides`}
                  onChange={(e) => setPart(i, { slides: Number(e.target.value) })} />
              </td>
            </tr>
          ))}
        </tbody>
        <tfoot>
          <tr>
            <td>Total</td>
            <td className={total === plan.minutes_per_class ? '' : 'warn'}>
              {total} of {plan.minutes_per_class} min
            </td>
            <td />
          </tr>
        </tfoot>
      </table>
      <div className="buttons">
        <button type="button" onClick={save} disabled={!dirty || busy}>
          {busy ? 'Saving…' : 'Save outline'}
        </button>
        <button type="button" className="primary" onClick={approve} disabled={dirty || busy || !o || row.state === 'approved'}>
          Approve outline
        </button>
        {dirty && <span className="warn">Unsaved changes</span>}
      </div>
      <ErrorBox error={error} title="That did not work." />
    </div>
  )
}
