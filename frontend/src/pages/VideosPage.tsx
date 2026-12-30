// A lesson's YouTube suggestions: confirm the search words (the only thing sent), then accept or reject each video
// by its title, channel and length. Accepted videos go into the lesson spec and Videos.html in the lesson folder.
import { useState } from 'react'
import { ApiError, api, type Job } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad } from '../common.tsx'
import { JobStatus, useJob } from '../jobs.tsx'
import { Link } from '../router.tsx'

type Video = { id: number; video_id: string; title: string; channel: string; length: string; url: string; status: 'suggested' | 'accepted' | 'rejected' }
type VideosData = {
  lesson: { id: number; week: number; title: string; course_id: number; course: string }
  default_query: string
  searches: { query: string; created_at: string; sent: boolean }[]
  videos: Video[]
  files: { id: number; filename: string; version: number }[]
  key_set: boolean
  searches_today: number
  search_limit: number
  terms_url: string
  job: Job | null
}

export function VideosPage({ lessonId }: { lessonId: number }) {
  const load = useLoad<VideosData>(`lessons/${lessonId}/videos`)
  const [data, setData] = useState<VideosData | null>(null)
  const d = data ?? load.data
  const reload = async () => setData(await api<VideosData>(`lessons/${lessonId}/videos`))
  const run = useJob(d?.job ?? undefined, reload)
  const [query, setQuery] = useState<string | null>(null)
  const [ok, setOk] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const words = query ?? d?.default_query ?? ''

  async function search() {
    setOk(false)
    await run.start(`lessons/${lessonId}/videos`, { query: words, confirm: true })
  }

  async function decide(v: Video, status: Video['status']) {
    setError(null)
    try {
      await api(`videos/${v.id}`, { method: 'PUT', json: { status } })
      await reload()
    } catch (e) {
      setError(asError(e))
    }
  }

  const groups: [string, Video['status']][] = [['To rate', 'suggested'], ['Accepted', 'accepted'], ['Rejected', 'rejected']]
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
      {load.loading && !d && <Loading what="the videos" />}
      <ErrorBox error={load.error} title="Could not load the videos." />
      {d && (
        <>
          <h1>Videos: {d.lesson.title}</h1>
          <div className="panel">
            <h2>Search YouTube</h2>
            <p>
              Only these words go to YouTube, once, for this search. Nothing else about the lesson is sent. Searches
              today: {d.searches_today} of {d.search_limit}.
            </p>
            {!d.key_set && <p className="warn">YOUTUBE_API_KEY is not set in .env yet. Add it there yourself, then search.</p>}
            <div className="fields">
              <label>
                Search words
                <input value={words} maxLength={100} onChange={(e) => setQuery(e.target.value)} />
              </label>
            </div>
            <label className="check">
              <input type="checkbox" checked={ok} onChange={(e) => setOk(e.target.checked)} />
              <span>Send these words to YouTube.</span>
            </label>
            <div className="buttons">
              <button type="button" className="primary" disabled={!ok || !words.trim() || run.active || !d.key_set} onClick={search}>
                {run.active ? 'Searching…' : 'Search YouTube'}
              </button>
            </div>
            <JobStatus job={run.job} waitedLong={run.waitedLong} runningText="Asking YouTube…" />
            <ErrorBox error={run.error ?? error} />
          </div>
          {groups.map(([name, status]) => {
            const list = d.videos.filter((v) => v.status === status)
            if (status !== 'suggested' && list.length === 0) return null
            return (
              <div key={status}>
                <h2>
                  {name} ({list.length})
                </h2>
                {list.length === 0 ? (
                  <p className="empty">Nothing to rate. Search above.</p>
                ) : (
                  <div className="tablewrap">
                    <table>
                      <thead>
                        <tr>
                          <th scope="col">Title</th>
                          <th scope="col">Channel</th>
                          <th scope="col">Length</th>
                          <th scope="col">
                            <span className="sr-only">Actions</span>
                          </th>
                        </tr>
                      </thead>
                      <tbody>
                        {list.map((v) => (
                          <tr key={v.id}>
                            <td>
                              <a href={v.url} target="_blank" rel="noreferrer noopener">
                                {v.title}
                              </a>
                            </td>
                            <td>{v.channel}</td>
                            <td className="num">{v.length}</td>
                            <td className="rowbuttons">
                              {status !== 'accepted' && (
                                <button type="button" onClick={() => decide(v, 'accepted')}>
                                  Accept
                                </button>
                              )}
                              {status !== 'rejected' && (
                                <button type="button" onClick={() => decide(v, 'rejected')}>
                                  Reject
                                </button>
                              )}
                              {status !== 'suggested' && (
                                <button type="button" onClick={() => decide(v, 'suggested')}>
                                  Undo
                                </button>
                              )}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </div>
            )
          })}
          {d.files.length > 0 && (
            <p className="muted">
              Accepted videos are in the lesson spec and in {d.files[0].filename} in the lesson folder.
            </p>
          )}
          <p className="muted">
            Results from YouTube. <a href={d.terms_url} target="_blank" rel="noreferrer noopener">YouTube Terms of Service</a>.
            Videos you do not accept are removed after 30 days.
          </p>
        </>
      )}
    </section>
  )
}
