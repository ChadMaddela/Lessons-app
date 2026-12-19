import { useEffect, useState, type FormEvent } from 'react'
import { api, type ApiError, type Job, type LessonDetail, type Output } from '../api.ts'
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
  const latest = lesson.jobs[0]
  const [job, setJob] = useState<Job | null>(latest && ['queued', 'running'].includes(latest.status) ? latest : null)
  const [error, setError] = useState<ApiError | null>(null)
  const [now, setNow] = useState(() => Date.now())
  const active = job !== null && (job.status === 'queued' || job.status === 'running')

  useEffect(() => {
    if (!job || !active) return
    const timer = window.setInterval(async () => {
      setNow(Date.now())
      try {
        const next = await api<Job>(`jobs/${job.id}`)
        setJob(next)
        if (next.status === 'done' || next.status === 'failed') await onFinished()
      } catch (e) {
        setError(asError(e))
      }
    }, 1500)
    return () => window.clearInterval(timer)
  }, [job, active, onFinished])

  async function start(force: boolean) {
    setError(null)
    try {
      setJob(await api<Job>(`lessons/${lesson.id}/build`, { json: { force } }))
      setNow(Date.now())
    } catch (e) {
      setError(asError(e))
    }
  }

  async function openFolder() {
    setError(null)
    try {
      await api(`lessons/${lesson.id}/open-folder`, { json: {} })
    } catch (e) {
      setError(asError(e))
    }
  }

  const waitedLong = job?.status === 'queued' && now - new Date(job.created_at).getTime() > 8000
  return (
    <div className="actions">
      <div className="buttons">
        <button type="button" className="primary" onClick={() => start(false)} disabled={!lesson.spec || active}>
          {active ? 'Building…' : 'Build slides'}
        </button>
        <button type="button" onClick={openFolder}>
          Open lesson folder
        </button>
      </div>
      <div aria-live="polite" className="status">
        {job?.status === 'queued' && <p>Waiting in the queue…</p>}
        {waitedLong && (
          <p className="warn">
            Still waiting. Is the worker running? Start it with <code>.venv\Scripts\python manage.py run_worker</code>.
          </p>
        )}
        {job?.status === 'running' && <p>Building the deck. A full lesson takes about two minutes.</p>}
        {job?.status === 'done' && (
          <p className="okline">
            {job.result.message}
            {job.result.skipped && (
              <>
                {' '}
                <button type="button" className="link" onClick={() => start(true)}>
                  Build a new version anyway
                </button>
              </>
            )}
          </p>
        )}
        {job?.status === 'failed' && (
          <p className="error" role="alert">
            <strong>The build failed.</strong> {job.error}
          </p>
        )}
      </div>
      <ErrorBox error={error} />
    </div>
  )
}

const STATE_TEXT: Record<Output['state'], string> = {
  unchanged: 'As built',
  edited: 'Edited by you',
  missing: 'Missing from folder',
}

function Files({ lesson, onChange }: { lesson: LessonDetail; onChange: () => Promise<void> }) {
  const [error, setError] = useState<ApiError | null>(null)
  const slides = lesson.outputs.filter((o) => o.kind === 'slides')

  async function act(o: Output, action: 'open' | 'approve') {
    setError(null)
    try {
      await api(`outputs/${o.id}/${action}`, { json: {} })
      if (action === 'approve') await onChange()
    } catch (e) {
      setError(asError(e))
    }
  }

  return (
    <div>
      <h2>Slide files</h2>
      <p className="muted">
        The app never overwrites a file. Edit any version in PowerPoint; the next build is saved as a new version.
      </p>
      <ErrorBox error={error} />
      {slides.length === 0 ? (
        <p className="empty">No slides built yet.</p>
      ) : (
        <table>
          <thead>
            <tr>
              <th scope="col">File</th>
              <th scope="col">Built</th>
              <th scope="col" className="num">
                From spec
              </th>
              <th scope="col" className="num">
                Slides
              </th>
              <th scope="col">State</th>
              <th scope="col">Approval</th>
              <th scope="col">
                <span className="sr-only">Actions</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {slides.map((o) => (
              <tr key={o.id}>
                <td>{o.filename}</td>
                <td>{when(o.created_at)}</td>
                <td className="num">v{o.spec_version}</td>
                <td className="num">{o.slide_count}</td>
                <td>
                  <span className={`tag ${o.state === 'unchanged' ? '' : o.state === 'edited' ? 'note' : 'bad'}`}>
                    {STATE_TEXT[o.state]}
                  </span>
                  {o.checks.length > 0 && (
                    <span className="tag bad" title={o.checks.join('\n')}>
                      {o.checks.length} check problem{o.checks.length > 1 ? 's' : ''}
                    </span>
                  )}
                </td>
                <td>
                  {o.approval === 'as approved' && <span className="tag ok">Approved {when(o.approved_at)}</span>}
                  {o.approval === 'changed since approval' && <span className="tag note">Changed since approval</span>}
                  {!o.approval && <span className="muted">Draft</span>}
                </td>
                <td className="rowbuttons">
                  <button type="button" onClick={() => act(o, 'open')} disabled={o.state === 'missing'}>
                    Open
                  </button>
                  <a className="button" href={`/api/outputs/${o.id}/download`} aria-disabled={o.state === 'missing'}>
                    Download
                  </a>
                  {o.approval !== 'as approved' && (
                    <button type="button" onClick={() => act(o, 'approve')} disabled={o.state === 'missing'}>
                      Approve
                    </button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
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
