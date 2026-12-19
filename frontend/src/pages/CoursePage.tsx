import { useState, type FormEvent } from 'react'
import { api, type ApiError, type CourseDetail, type LessonRow } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad } from '../common.tsx'
import { Link, navigate } from '../router.tsx'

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
          <h2>Lessons</h2>
          {c.lessons.length === 0 ? (
            <p className="empty">No lessons yet. Add one below, then import its lesson spec.</p>
          ) : (
            <table>
              <thead>
                <tr>
                  <th scope="col" className="num">
                    Week
                  </th>
                  <th scope="col">Topic</th>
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
        </>
      )}
    </section>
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
