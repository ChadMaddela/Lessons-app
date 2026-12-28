import { useState, type FormEvent } from 'react'
import { api, type ApiError, type CourseDetail, type ExamRow, type LessonRow, type TemplateRow } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad } from '../common.tsx'
import { Link, navigate } from '../router.tsx'
import { StatusTag } from './TemplatesPage.tsx'
import { OutlineTag } from './OutlinePage.tsx'

export default function CoursePage({ id }: { id: number }) {
  const course = useLoad<CourseDetail>(`courses/${id}`)
  const c = course.data
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/">Courses</Link>
      </nav>
      {course.loading && <Loading what="the course" />}
      <ErrorBox error={course.error} title="Could not load the course." />
      {c && (
        <>
          <h1>{c.name}</h1>
          <p className="muted">
            {c.term} · {c.minutes_per_class} minutes per class · folder <code>{c.folder}</code>
          </p>
          <p className="buttons">
            <Link className="button" href={`/courses/${c.id}/syllabus`}>
              Syllabus review
            </Link>
            <Link className="button" href={`/courses/${c.id}/outlines`}>
              Outline review
            </Link>
            <Link className="button" href={`/courses/${c.id}/tos`}>
              Table of specifications
            </Link>
          </p>
          <h2>Lessons</h2>
          {c.lessons.length === 0 ? (
            <p className="empty">No lessons yet. Read the syllabus and approve its topics, or add a lesson below.</p>
          ) : (
            <table>
              <thead>
                <tr>
                  <th scope="col" className="num">
                    Week
                  </th>
                  <th scope="col">Topic</th>
                  <th scope="col">Outline</th>
                  <th scope="col">Spec</th>
                  <th scope="col">Latest slides</th>
                </tr>
              </thead>
              <tbody>
                {c.lessons.map((l) => (
                  <tr key={l.id}>
                    <td className="num">{l.week}</td>
                    <td>
                      <Link href={`/lessons/${l.id}`}>{l.title}</Link>
                    </td>
                    <td>
                      <OutlineTag state={l.outline_state} />
                    </td>
                    <td>{l.spec_version ? `v${l.spec_version}` : <span className="muted">none yet</span>}</td>
                    <td>
                      {l.latest_slides ? (
                        <>
                          v{l.latest_slides.version}
                          {l.latest_slides.approved && <span className="tag ok">approved</span>}
                        </>
                      ) : (
                        <span className="muted">not built</span>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          <AddLesson courseId={c.id} nextWeek={Math.min(18, Math.max(0, ...c.lessons.map((l) => l.week)) + 1)} />

          <h2>Exams</h2>
          {c.exams.length === 0 ? (
            <p className="empty">No exams yet. Make one below from the problem templates you have signed off.</p>
          ) : (
            <table>
              <thead>
                <tr>
                  <th scope="col">Exam</th>
                  <th scope="col">Kind</th>
                  <th scope="col">Latest files</th>
                </tr>
              </thead>
              <tbody>
                {c.exams.map((e) => (
                  <tr key={e.id}>
                    <td>
                      <Link href={`/exams/${e.id}`}>{e.name}</Link> <span className="muted">{e.title}</span>
                    </td>
                    <td>{e.kind}</td>
                    <td>{e.latest_version ? `v${e.latest_version}` : <span className="muted">not built</span>}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
          <NewExam courseId={c.id} />
        </>
      )}
    </section>
  )
}

function NewExam({ courseId }: { courseId: number }) {
  const templates = useLoad<TemplateRow[]>('templates')
  const [counts, setCounts] = useState<Record<string, { count: number; points: number }>>({})
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  const rows = (templates.data ?? []).map((t) => ({ t, ...(counts[t.id] ?? { count: 0, points: 10 }) }))
  const chosen = rows.filter((r) => r.count > 0)
  const total = chosen.reduce((s, r) => s + r.count * r.points, 0)
  const blocked = chosen.filter((r) => r.t.status !== 'approved')

  function set(id: string, field: 'count' | 'points', value: number) {
    setCounts((old) => ({ ...old, [id]: { ...(old[id] ?? { count: 0, points: 10 }), [field]: value } }))
  }

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    setBusy(true)
    setError(null)
    try {
      const exam = await api<ExamRow>(`courses/${courseId}/exams`, {
        json: {
          name: form.get('name'),
          kind: form.get('kind'),
          title: form.get('title'),
          fmt: form.get('fmt'),
          items: chosen.map((r) => ({ template: r.t.id, count: r.count, points: r.points })),
        },
      })
      navigate(`/exams/${exam.id}`)
    } catch (err) {
      setError(asError(err))
      setBusy(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit} aria-labelledby="new-exam">
      <h2 id="new-exam">New exam</h2>
      <div className="fields">
        <label>
          Name
          <input name="name" required maxLength={80} placeholder="Midterm 2026" />
        </label>
        <label>
          Kind
          <select name="kind" defaultValue="Midterm">
            <option>Midterm</option>
            <option>Final</option>
          </select>
        </label>
        <label>
          Title on the paper
          <input name="title" required maxLength={120} placeholder="Midterm Examination" />
        </label>
        <label>
          Format
          <select name="fmt" defaultValue="mc">
            <option value="mc">Multiple choice (A to D)</option>
            <option value="solve">Solve and show work</option>
          </select>
        </label>
      </div>
      <ErrorBox error={templates.error} title="Could not load the problem templates." />
      {templates.data && (
        <table className="itemgrid">
          <caption className="sr-only">Problems per template</caption>
          <thead>
            <tr>
              <th scope="col">Problem template</th>
              <th scope="col">Sign-off</th>
              <th scope="col">Problems</th>
              <th scope="col">Points each</th>
              <th scope="col" className="num">
                Points
              </th>
            </tr>
          </thead>
          <tbody>
            {rows.map((r) => (
              <tr key={r.t.id}>
                <td>
                  <Link href={`/templates/${r.t.id}`}>{r.t.title}</Link>
                </td>
                <td>
                  <StatusTag status={r.t.status} />
                </td>
                <td>
                  <input
                    type="number"
                    min={0}
                    max={20}
                    value={r.count}
                    aria-label={`Problems from ${r.t.title}`}
                    onChange={(e) => set(r.t.id, 'count', Math.max(0, Number(e.target.value)))}
                  />
                </td>
                <td>
                  <input
                    type="number"
                    min={1}
                    max={100}
                    value={r.points}
                    aria-label={`Points each for ${r.t.title}`}
                    onChange={(e) => set(r.t.id, 'points', Math.max(1, Number(e.target.value)))}
                  />
                </td>
                <td className="num">{r.count * r.points}</td>
              </tr>
            ))}
          </tbody>
          <tfoot>
            <tr>
              <td colSpan={4}>Total</td>
              <td className="num">{total}</td>
            </tr>
          </tfoot>
        </table>
      )}
      {blocked.length > 0 && (
        <p className="warn">
          {blocked.map((r) => r.t.title).join(', ')} {blocked.length > 1 ? 'are' : 'is'} not signed off. You can save the exam,
          but it will not build until you sign {blocked.length > 1 ? 'them' : 'it'} off.
        </p>
      )}
      <ErrorBox error={error} title="Could not make the exam." />
      <button type="submit" className="primary" disabled={busy || chosen.length === 0}>
        {busy ? 'Saving…' : 'Save exam'}
      </button>
    </form>
  )
}

function AddLesson({ courseId, nextWeek }: { courseId: number; nextWeek: number }) {
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    setBusy(true)
    try {
      const lesson = await api<LessonRow>(`courses/${courseId}/lessons`, {
        json: { week: Number(form.get('week')), title: form.get('title') },
      })
      navigate(`/lessons/${lesson.id}`)
    } catch (err) {
      setError(asError(err))
      setBusy(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit} aria-labelledby="add-lesson">
      <h2 id="add-lesson">Add a lesson</h2>
      <div className="fields">
        <label className="narrow">
          Week
          <input name="week" type="number" min={1} max={18} defaultValue={nextWeek} required />
        </label>
        <label className="wide">
          Topic
          <input name="title" required maxLength={200} placeholder="Equilibrium of a particle in two dimensions" />
        </label>
      </div>
      <ErrorBox error={error} title="Could not add the lesson." />
      <button type="submit" className="primary" disabled={busy}>
        {busy ? 'Adding…' : 'Add lesson'}
      </button>
    </form>
  )
}
