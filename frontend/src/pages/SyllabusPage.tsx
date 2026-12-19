import { useEffect, useState, type FormEvent } from 'react'
import {
  api,
  ApiError,
  type CoursePlan,
  type RowKind,
  type SplitPart,
  type SyllabusDetail,
  type SyllabusPage as PageData,
  type SyllabusRow,
} from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link } from '../router.tsx'

const KIND_TEXT: Record<RowKind, string> = { lesson: 'Lesson', exam: 'Exam', other: 'Other (no lesson)' }

export const lines = (text: string) =>
  text
    .split('\n')
    .map((s) => s.trim())
    .filter(Boolean)

/** Rows a text box needs to show all its text, counting wrapped lines (about 30 characters a line). */
const boxRows = (text: string) => Math.max(2, text.split('\n').reduce((n, l) => n + Math.max(1, Math.ceil(l.length / 30)), 0))

type EditRow = Omit<SyllabusRow, 'subtopics' | 'outcomes'> & { subtopics: string; outcomes: string }

const toEdit = (r: SyllabusRow): EditRow => ({ ...r, subtopics: r.subtopics.join('\n'), outcomes: r.outcomes.join('\n') })
const fromEdit = (r: EditRow): SyllabusRow => ({ ...r, subtopics: lines(r.subtopics), outcomes: lines(r.outcomes) })

export default function SyllabusPage({ courseId }: { courseId: number }) {
  const loaded = useLoad<PageData>(`courses/${courseId}/syllabus`)
  const [page, setPage] = useState<PageData | null>(null)
  useEffect(() => {
    if (loaded.data) setPage(loaded.data)
  }, [loaded.data])

  async function show(id: number) {
    setPage(await api<PageData>(`syllabus/${id}`))
  }

  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href={`/courses/${courseId}`}>{page?.course.name ?? 'Course'}</Link>
      </nav>
      <h1>Syllabus review</h1>
      {loaded.loading && !page && <Loading what="the syllabus" />}
      <ErrorBox error={loaded.error} title="Could not load the syllabus." />
      {page && (
        <>
          <Upload courseId={courseId} onDone={setPage} hasCurrent={page.current !== null} />
          {page.versions.length > 1 && page.current && (
            <label className="narrow">
              Version
              <select value={page.current.id} onChange={(e) => void show(Number(e.target.value))}>
                {page.versions.map((v) => (
                  <option key={v.id} value={v.id}>
                    v{v.version} ({v.file_type}) {when(v.created_at)}
                    {v.approved_at ? ', approved' : ''}
                  </option>
                ))}
              </select>
            </label>
          )}
          {page.current ? (
            <Review key={`${page.current.id}-${page.current.revision}`} page={page} current={page.current} onChange={setPage} />
          ) : (
            <p className="empty">No syllabus yet. Upload the Word or PDF file above, or start a table by hand.</p>
          )}
        </>
      )}
    </section>
  )
}

function Upload({ courseId, onDone, hasCurrent }: { courseId: number; onDone: (p: PageData) => void; hasCurrent: boolean }) {
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const formEl = e.currentTarget
    const form = new FormData(formEl)
    const file = form.get('file')
    if (!(file instanceof File) || file.size === 0) {
      setError(new ApiError(0, 'Choose a .docx or .pdf file first.'))
      return
    }
    setBusy(true)
    setError(null)
    try {
      onDone(await api<PageData>(`courses/${courseId}/syllabus`, { form }))
      formEl.reset()
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }

  async function byHand() {
    setBusy(true)
    setError(null)
    try {
      onDone(await api<PageData>(`courses/${courseId}/syllabus`, { json: { manual: true } }))
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit} aria-labelledby="upload-syllabus">
      <h2 id="upload-syllabus">{hasCurrent ? 'Read another syllabus file' : 'Read a syllabus'}</h2>
      <p className="muted">
        Word (.docx) or PDF with a text layer, up to 20 MB. The file stays on this PC, is kept in the course’s
        “00 Syllabus” folder and is marked private. Reading uses rules only, no AI.
      </p>
      <div className="buttons">
        <input name="file" type="file" accept=".docx,.pdf" aria-label="Syllabus file" style={{ maxWidth: '24rem' }} />
        <button type="submit" className="primary" disabled={busy}>
          {busy ? 'Reading…' : 'Read syllabus'}
        </button>
        <button type="button" onClick={byHand} disabled={busy}>
          Start a table by hand
        </button>
      </div>
      <ErrorBox error={error} title="Could not read the syllabus." />
    </form>
  )
}

function Review({ page, current, onChange }: { page: PageData; current: SyllabusDetail; onChange: (p: PageData) => void }) {
  const [rows, setRows] = useState<EditRow[]>(() => current.rows.map(toEdit))
  const [dirty, setDirty] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  function update(i: number, change: Partial<EditRow>) {
    setRows((old) => old.map((r, j) => (j === i ? { ...r, ...change } : r)))
    setDirty(true)
  }
  function remove(i: number) {
    setRows((old) => old.filter((_, j) => j !== i))
    setDirty(true)
  }
  function add() {
    const last = rows[rows.length - 1]
    const week = last?.week_to ? Math.min(30, last.week_to + 1) : 1
    setRows((old) => [...old, { id: '', week_from: week, week_to: week, kind: 'lesson', topic: '', subtopics: '', outcomes: '', hours: null }])
    setDirty(true)
  }

  async function run(action: () => Promise<PageData>) {
    setBusy(true)
    setError(null)
    try {
      onChange(await action())
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }
  const save = () => run(() => api<PageData>(`syllabus/${current.id}`, { method: 'PUT', json: { rows: rows.map(fromEdit), revision: current.revision } }))
  const approve = () => run(() => api<PageData>(`syllabus/${current.id}/approve`, { json: { revision: current.revision } }))

  const source = current.file_type === 'manual' ? 'typed in' : `${current.filename}, read ${current.read_rows} rows`
  return (
    <>
      <p>
        <strong>Syllabus v{current.version}</strong> <span className="muted">({source}) · {current.label}</span>{' '}
        {current.file_type !== 'manual' && (
          <span className="tag note">
            {current.corrections} correction{current.corrections === 1 ? '' : 's'} since reading
          </span>
        )}
        {current.approval === 'approved' && <span className="tag ok">Topics approved {when(current.approved_at)}</span>}
        {current.approval === 'changed since approval' && <span className="tag bad">Changed since approval</span>}
      </p>
      {current.notes.length > 0 && <p className="muted">{current.notes.join(' ')}</p>}

      <h2>Topics</h2>
      <p className="muted">
        One row per topic. Put each subtopic and outcome on its own line. A topic over several weeks is split into
        parts by its subtopics; “Exam” and “Other” rows make no lesson.
      </p>
      <div className="tablewrap">
        <table className="edit">
          <thead>
            <tr>
              <th scope="col">Weeks</th>
              <th scope="col">Kind</th>
              <th scope="col">Topic</th>
              <th scope="col">Subtopics</th>
              <th scope="col">Outcomes</th>
              <th scope="col">Hours</th>
              <th scope="col">
                <span className="sr-only">Remove</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r, i) => (
              <tr key={i}>
                <td className="weeks">
                  <input type="number" min={1} max={30} value={r.week_from ?? ''} aria-label={`Row ${i + 1} first week`}
                    onChange={(e) => update(i, { week_from: e.target.value ? Number(e.target.value) : null })} />
                  <span aria-hidden="true">to</span>
                  <input type="number" min={1} max={30} value={r.week_to ?? ''} aria-label={`Row ${i + 1} last week`}
                    onChange={(e) => update(i, { week_to: e.target.value ? Number(e.target.value) : null })} />
                </td>
                <td>
                  <select value={r.kind} aria-label={`Row ${i + 1} kind`} onChange={(e) => update(i, { kind: e.target.value as RowKind })}>
                    {Object.entries(KIND_TEXT).map(([k, t]) => (
                      <option key={k} value={k}>
                        {t}
                      </option>
                    ))}
                  </select>
                </td>
                <td>
                  <textarea rows={boxRows(r.topic)} value={r.topic} aria-label={`Row ${i + 1} topic`} onChange={(e) => update(i, { topic: e.target.value })} />
                </td>
                <td>
                  <textarea rows={boxRows(r.subtopics)} value={r.subtopics}
                    aria-label={`Row ${i + 1} subtopics`} onChange={(e) => update(i, { subtopics: e.target.value })} />
                </td>
                <td>
                  <textarea rows={boxRows(r.outcomes)} value={r.outcomes}
                    aria-label={`Row ${i + 1} outcomes`} onChange={(e) => update(i, { outcomes: e.target.value })} />
                </td>
                <td>
                  <input type="number" min={0} max={100} step={0.5} value={r.hours ?? ''} aria-label={`Row ${i + 1} hours`}
                    onChange={(e) => update(i, { hours: e.target.value ? Number(e.target.value) : null })} />
                </td>
                <td>
                  <button type="button" className="link" onClick={() => remove(i)} aria-label={`Remove row ${i + 1}`}>
                    Remove
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
      <div className="buttons">
        <button type="button" onClick={add}>
          Add a row
        </button>
        <button type="button" className="primary" onClick={save} disabled={!dirty || busy}>
          {busy ? 'Saving…' : 'Save changes'}
        </button>
        {dirty && <span className="warn">Unsaved changes</span>}
      </div>
      <ErrorBox error={error} title="That did not work." />

      <PlanEditor plan={page.course} onSaved={() => run(() => api<PageData>(`syllabus/${current.id}`))} />

      <h2>Fit to {page.course.weeks} weeks</h2>
      {current.flags.length > 0 ? (
        <ul className="flags">
          {current.flags.map((f) => (
            <li key={f} className="warn">
              {f}
            </li>
          ))}
        </ul>
      ) : (
        <p className="okline">Every week has one topic and nothing is left over.</p>
      )}
      <table>
        <thead>
          <tr>
            <th scope="col" className="num">
              Week
            </th>
            <th scope="col">Lesson</th>
            <th scope="col" className="num">
              Subtopics
            </th>
            <th scope="col" className="num">
              Minutes
            </th>
          </tr>
        </thead>
        <tbody>
          {current.plan.map((p) => (
            <tr key={p.week}>
              <td className="num">{p.week}</td>
              <td>
                {p.kind === 'lesson' && p.title}
                {p.kind === 'exam' && <span className="tag note">{p.title || 'Exam'}</span>}
                {p.kind === 'other' && <span className="muted">{p.title} (no lesson)</span>}
                {p.kind === 'empty' && <span className="tag bad">No topic</span>}
              </td>
              <td className="num">{p.kind === 'lesson' ? p.subtopics.length : ''}</td>
              <td className="num">{p.minutes || ''}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <div className="panel">
        <h2>Approve topics</h2>
        <p className="muted">
          Makes a lesson, its folder and a draft outline for each lesson week. A lesson that already has a lesson spec,
          or an outline you edited, is left alone. Folder names stay as first made.
        </p>
        <button type="button" className="primary" onClick={approve} disabled={dirty || busy}>
          Approve topics
        </button>
        {dirty && <span className="warn"> Save your changes first.</span>}
        {current.approved_at && <Applied applied={current.applied} courseId={page.course.id} />}
      </div>
    </>
  )
}

const APPLIED_TEXT: [keyof SyllabusDetail['applied'], string][] = [
  ['created', 'New lessons'],
  ['updated', 'Updated from this syllabus'],
  ['outline_added', 'Your lessons, outline added (title kept)'],
  ['kept_spec', 'Kept: already has a lesson spec'],
  ['kept_edited', 'Kept: you edited the outline'],
  ['not_in_plan', 'Lessons in weeks this syllabus has no lesson for (left alone)'],
]

function Applied({ applied, courseId }: { applied: SyllabusDetail['applied']; courseId: number }) {
  return (
    <>
      <ul className="checks">
        {APPLIED_TEXT.filter(([k]) => (applied[k] ?? []).length > 0).map(([k, text]) => (
          <li key={k}>
            {text}: week {(applied[k] ?? []).join(', ')}
          </li>
        ))}
      </ul>
      <p>
        Next: <Link href={`/courses/${courseId}/outlines`}>review the lesson outlines</Link>.
      </p>
    </>
  )
}

export function PlanEditor({ plan, onSaved }: { plan: CoursePlan; onSaved: () => void }) {
  const [weeks, setWeeks] = useState(plan.weeks)
  const [minutes, setMinutes] = useState(plan.minutes_per_class)
  const [split, setSplit] = useState<SplitPart[]>(plan.split)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  const total = split.reduce((s, p) => s + p.minutes, 0)
  const changed = weeks !== plan.weeks || minutes !== plan.minutes_per_class || JSON.stringify(split) !== JSON.stringify(plan.split)

  function setPart(i: number, change: Partial<SplitPart>) {
    setSplit((old) => old.map((p, j) => (j === i ? { ...p, ...change } : p)))
  }

  async function save() {
    setBusy(true)
    setError(null)
    try {
      await api<CoursePlan>(`courses/${plan.id}/plan`, { method: 'PUT', json: { weeks, minutes_per_class: minutes, split } })
      onSaved()
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }

  return (
    <details className="panel">
      <summary>
        Class plan: {plan.weeks} weeks, {plan.minutes_per_class} min a class, {plan.problems} worked problems
      </summary>
      <div className="fields">
        <label>
          Weeks in the term
          <input type="number" min={1} max={18} value={weeks} onChange={(e) => setWeeks(Number(e.target.value))} />
        </label>
        <label>
          Minutes per class
          <input type="number" min={30} max={600} value={minutes} onChange={(e) => setMinutes(Number(e.target.value))} />
        </label>
      </div>
      <table className="itemgrid">
        <caption className="sr-only">Parts of a class</caption>
        <thead>
          <tr>
            <th scope="col">Part of a class</th>
            <th scope="col">Minutes</th>
            <th scope="col">Slides</th>
          </tr>
        </thead>
        <tbody>
          {split.map((p, i) => (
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
            <td className={total === minutes ? '' : 'warn'}>
              {total} of {minutes} min
            </td>
            <td />
          </tr>
        </tfoot>
      </table>
      <p className="muted">
        Changing only the class length rescales the parts. New outlines use this plan; outlines you already have keep
        theirs.
      </p>
      <button type="button" className="primary" onClick={save} disabled={!changed || busy}>
        Save class plan
      </button>
      <ErrorBox error={error} title="Could not save the class plan." />
    </details>
  )
}
