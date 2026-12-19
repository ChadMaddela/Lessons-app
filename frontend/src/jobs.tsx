// Background jobs (deck and exam builds): start one, poll it, show its state.
import { useEffect, useState } from 'react'
import { api, type ApiError, type Job } from './api.ts'
import { asError } from './common.tsx'

export function useJob(initial: Job | undefined, onFinished: () => Promise<void>) {
  const [job, setJob] = useState<Job | null>(initial && ['queued', 'running'].includes(initial.status) ? initial : null)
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

  async function start(path: string, body: Record<string, unknown>) {
    setError(null)
    try {
      setJob(await api<Job>(path, { json: body }))
      setNow(Date.now())
    } catch (e) {
      setError(asError(e))
    }
  }

  const waitedLong = job?.status === 'queued' && now - new Date(job.created_at).getTime() > 8000
  return { job, error, active, waitedLong, start, setError }
}

export function JobStatus({ job, waitedLong, runningText, onAgain }: {
  job: Job | null
  waitedLong: boolean
  runningText: string
  onAgain?: () => void
}) {
  return (
    <div aria-live="polite" className="status">
      {job?.status === 'queued' && <p>Waiting in the queue…</p>}
      {waitedLong && (
        <p className="warn">
          Still waiting. Is the worker running? Start the app with <code>.venv\Scripts\python scripts\run_app.py</code>.
        </p>
      )}
      {job?.status === 'running' && <p>{runningText}</p>}
      {job?.status === 'done' && (
        <p className="okline">
          {job.result.message}
          {job.result.skipped && onAgain && (
            <>
              {' '}
              <button type="button" className="link" onClick={onAgain}>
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
  )
}
