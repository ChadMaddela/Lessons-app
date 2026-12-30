import { useState, type FormEvent } from 'react'
import { api, type ApiError, type LessonDetail } from '../api.ts'
import { JobStatus, useJob } from '../jobs.tsx'
import Outputs from '../outputs.tsx'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link } from '../router.tsx'
import SlideEditor from './SlideEditor.tsx'

export default function LessonPage({ id }: { id: number }) {
  const lesson = useLoad<LessonDetail>(`lessons/${id}`)
  const l = lesson.data
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/">Courses</Link>
        {l && (
          <>
            {' › '}
            <Link href={`/courses/${l.course.id}`}>
              {l.course.name} ({l.course.term})
            </Link>
          </>
        )}
      </nav>
      {lesson.loading && <Loading what="the lesson" />}
      <ErrorBox error={lesson.error} title="Could not load the lesson." />
      {l && (
        <>
          <h1>
            Week {l.week}: {l.title}
          </h1>
          <p className="muted">
            Spec {l.spec_version ? `v${l.spec_version}` : 'not imported yet'} · label <span className="tag">{l.label}</span> ·
            folder <code>{l.folder}</code>
          </p>
          <Build lesson={l} onFinished={lesson.reload} />
          <Files lesson={l} onChange={lesson.reload} />
          {l.spec ? (
            <SlideEditor lessonId={l.id} spec={l.spec} onSaved={lesson.reload} />
          ) : (
            <p className="empty">No lesson spec yet. Import one below to edit slides and build the deck.</p>
          )}
          <SpecPanel lesson={l} onImported={lesson.reload} />
        </>
      )}
    </section>
  )
}

function Build({ lesson, onFinished }: { lesson: LessonDetail; onFinished: () => Promise<void> }) {
  const run = useJob(lesson.jobs[0], onFinished)
  const build = (force: boolean) => run.start(`lessons/${lesson.id}/build`, { force })

  async function openFolder() {
    run.setError(null)
    try {
      await api(`lessons/${lesson.id}/open-folder`, { json: {} })
    } catch (e) {
      run.setError(asError(e))
    }
  }

  return (
    <div className="actions">
      <div className="buttons">
        <button type="button" className="primary" onClick={() => build(false)} disabled={!lesson.spec || run.active}>
          {run.active ? 'Building…' : 'Build slides'}
        </button>
        <Link href={`/lessons/${lesson.id}/draft`} className="button">
          Lesson draft
        </Link>
        <Link href={`/lessons/${lesson.id}/pages`} className="button">
          Book pages
        </Link>
        <Link href={`/lessons/${lesson.id}/questions`} className="button">
          Conceptual questions
        </Link>
        <Link href={`/lessons/${lesson.id}/quiz`} className="button">
          Quiz
        </Link>
        <Link href={`/lessons/${lesson.id}/videos`} className="button">
          Videos
        </Link>
        <button type="button" onClick={openFolder}>
          Open lesson folder
        </button>
      </div>
      {!lesson.spec && (
        <p className="muted">
          Build slides needs a lesson spec. <Link href={`/lessons/${lesson.id}/draft`}>Draft this lesson</Link> from its approved
          outline, or import a spec below.
        </p>
      )}
      <JobStatus job={run.job} waitedLong={run.waitedLong} onAgain={() => build(true)}
        runningText="Building the deck. A full lesson takes about two minutes." />
      <ErrorBox error={run.error} />
    </div>
  )
}

function Files({ lesson, onChange }: { lesson: LessonDetail; onChange: () => Promise<void> }) {
  const slides = lesson.outputs.filter((o) => o.kind === 'slides')
  return (
    <div>
      <h2>Slide files</h2>
      <p className="muted">
        The app never overwrites a file. Edit any version in PowerPoint; the next build is saved as a new version.
      </p>
      {slides.length === 0 ? <p className="empty">No slides built yet.</p> : <Outputs outputs={slides} onChange={onChange} showSlides />}
    </div>
  )
}
function SpecPanel({ lesson, onImported }: { lesson: LessonDetail; onImported: () => Promise<void> }) {
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const formEl = e.currentTarget
    setBusy(true)
    setError(null)
    try {
      await api(`lessons/${lesson.id}/import`, { form: new FormData(formEl) })
      formEl.reset()
      await onImported()
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }

  return (
    <div>
      <h2>Lesson spec</h2>
      <form className="panel" onSubmit={submit} aria-labelledby="import-spec">
        <h3 id="import-spec">Import a spec file</h3>
        <p className="muted">A .json lesson spec, up to 2 MB. It becomes the next spec version; older versions are kept.</p>
        <label>
          Spec file
          <input name="file" type="file" accept=".json,application/json" required />
        </label>
        <ErrorBox error={error} title="Could not import the file." />
        <button type="submit" disabled={busy}>
          {busy ? 'Importing…' : 'Import'}
        </button>
      </form>
      {lesson.spec_versions.length > 0 && (
        <>
          <h3>Spec versions</h3>
          <ul className="history">
            {lesson.spec_versions.map((v) => (
              <li key={v.version}>
                <strong>v{v.version}</strong> {when(v.created_at)} · {v.note}
              </li>
            ))}
          </ul>
        </>
      )}
    </div>
  )
}
