import { useState, type FormEvent } from 'react'
import { api, type ApiError, type Course } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad } from '../common.tsx'
import { Link, navigate } from '../router.tsx'

export default function CoursesPage() {
  const courses = useLoad<Course[]>('courses')
  return (
    <section>
      <h1>Courses</h1>
      {courses.loading && <Loading what="courses" />}
      <ErrorBox error={courses.error} title="Could not load courses." />
      {courses.data && courses.data.length === 0 && <p className="empty">No courses yet. Add your first one below.</p>}
      {courses.data && courses.data.length > 0 && (
        <table>
          <thead>
            <tr>
              <th scope="col">Course</th>
              <th scope="col">Term</th>
              <th scope="col" className="num">
                Lessons
              </th>
              <th scope="col" className="num">
                Minutes per class
              </th>
            </tr>
          </thead>
          <tbody>
            {courses.data.map((c) => (
              <tr key={c.id}>
                <td>
                  <Link href={`/courses/${c.id}`}>{c.name}</Link>
                </td>
                <td>{c.term}</td>
                <td className="num">{c.lesson_count}</td>
                <td className="num">{c.minutes_per_class}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      <AddCourse />
    </section>
  )
}

function AddCourse() {
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const form = new FormData(e.currentTarget)
    setBusy(true)
    try {
      const course = await api<Course>('courses', {
        json: {
          name: form.get('name'),
          code: form.get('code'),
          term: form.get('term'),
          minutes_per_class: Number(form.get('minutes')),
          instructor: form.get('instructor'),
        },
      })
      navigate(`/courses/${course.id}`)
    } catch (err) {
      setError(asError(err))
      setBusy(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit} aria-labelledby="add-course">
      <h2 id="add-course">Add a course</h2>
      <p className="muted">This also makes the course folders: 00 Syllabus, 01 Lessons, 02 Exams.</p>
      <div className="fields">
        <label>
          Course name
          <input name="name" required maxLength={120} placeholder="Engineering Mechanics - Statics" />
        </label>
        <label>
          Short name for slide footers
          <input name="code" maxLength={40} placeholder="Statics" />
        </label>
        <label>
          Term
          <input name="term" required maxLength={60} placeholder="2026-2027 Sem 2" />
        </label>
        <label>
          Minutes per class
          <input name="minutes" type="number" min={30} max={600} defaultValue={180} required />
        </label>
        <label>
          Instructor, for exam headers
          <input name="instructor" maxLength={120} placeholder="Engr. Your Name" />
        </label>
      </div>
      <ErrorBox error={error} title="Could not add the course." />
      <button type="submit" className="primary" disabled={busy}>
        {busy ? 'Adding…' : 'Add course'}
      </button>
    </form>
  )
}
