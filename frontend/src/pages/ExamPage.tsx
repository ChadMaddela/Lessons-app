import { useState } from 'react'
import { type ExamDetail } from '../api.ts'
import { ErrorBox, Loading, useLoad } from '../common.tsx'
import { JobStatus, useJob } from '../jobs.tsx'
import Outputs from '../outputs.tsx'
import { Link } from '../router.tsx'
import { StatusTag } from './TemplatesPage.tsx'

export default function ExamPage({ id }: { id: number }) {
  const exam = useLoad<ExamDetail>(`exams/${id}`)
  const e = exam.data
  return (
    <section>
      {e && (
        <nav aria-label="Breadcrumb" className="crumbs">
          <Link href={`/courses/${e.course.id}`}>{e.course.name}</Link>
        </nav>
      )}
      {exam.loading && !e && <Loading what="the exam" />}
      <ErrorBox error={exam.error} title="Could not load the exam." />
      {e && (
        <>
          <h1>{e.name}</h1>
          <p className="muted">
            {e.title} · {e.kind} · {e.fmt === 'mc' ? 'multiple choice' : 'show your solution'} · folder <code>{e.folder}</code>
          </p>

          <h2>Table of specifications</h2>
          <table>
            <thead>
              <tr>
                <th scope="col">Topic</th>
                <th scope="col">Template</th>
                <th scope="col">Difficulty</th>
                <th scope="col" className="num">
                  Items
                </th>
                <th scope="col" className="num">
                  Points each
                </th>
                <th scope="col" className="num">
                  Points
                </th>
                <th scope="col" className="num">
                  Share
                </th>
                <th scope="col">Item numbers</th>
                <th scope="col">Sign-off</th>
              </tr>
            </thead>
            <tbody>
              {e.tos.map((r, i) => (
                <tr key={r.template}>
                  <td>{r.topic}</td>
                  <td>
                    <Link href={`/templates/${e.items[i]?.template}`}>{r.template}</Link>
                  </td>
                  <td>{r.difficulty}</td>
                  <td className="num">{r.items}</td>
                  <td className="num">{r.points_each}</td>
                  <td className="num">{r.points}</td>
                  <td className="num">{r.percent}%</td>
                  <td>
                    {Object.keys(r.numbers).length === 0 ? (
                      <span className="muted">after the first build</span>
                    ) : (
                      Object.entries(r.numbers)
                        .map(([label, nums]) => `Set ${label}: ${nums.join(', ')}`)
                        .join(' · ')
                    )}
                  </td>
                  <td>
                    <StatusTag status={r.status} />
                  </td>
                </tr>
              ))}
            </tbody>
            <tfoot>
              <tr>
                <td colSpan={5}>Total</td>
                <td className="num">{e.total_points}</td>
                <td colSpan={3} />
              </tr>
            </tfoot>
          </table>

          <Build exam={e} onFinished={exam.reload} />

          {Object.keys(e.sets).length > 0 && (
            <>
              <h2>Problems in the latest build</h2>
              <div className="split">
                {Object.entries(e.sets).map(([label, items]) => (
                  <div key={label}>
                    <h3>Set {label}</h3>
                    <table>
                      <thead>
                        <tr>
                          <th scope="col" className="num">
                            No.
                          </th>
                          <th scope="col">Template</th>
                          <th scope="col">Given</th>
                        </tr>
                      </thead>
                      <tbody>
                        {items.map((it) => (
                          <tr key={it.number}>
                            <td className="num">{it.number}</td>
                            <td>{it.template}</td>
                            <td>
                              {Object.entries(it.params)
                                .map(([k, v]) => `${k} = ${v}`)
                                .join(', ')}
                            </td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                ))}
              </div>
            </>
          )}

          <h2>Files</h2>
          {e.outputs.length === 0 ? (
            <p className="empty">Nothing built yet.</p>
          ) : (
            <Outputs outputs={e.outputs} onChange={exam.reload} />
          )}
        </>
      )}
    </section>
  )
}

function Build({ exam, onFinished }: { exam: ExamDetail; onFinished: () => Promise<void> }) {
  const { job, error, active, waitedLong, start } = useJob(exam.jobs[0], onFinished)
  const blocked = exam.tos.filter((r) => r.status !== 'approved')
  const built = exam.outputs.length > 0
  const [reword, setReword] = useState(true)

  return (
    <div className="actions">
      <p className="muted">
        Builds Set A and Set B as Word files, each with its answer key, then reads the saved keys back and checks every
        answer against a fresh solution. Nothing is saved if any key is wrong.
      </p>
      {blocked.length > 0 && (
        <p className="warn">
          Sign off {blocked.map((r) => r.template).join(', ')} before building.
        </p>
      )}
      <label className="check">
        <input type="checkbox" checked={reword} onChange={(e) => setReword(e.target.checked)} />
        <span>
          Reword the problem text with the offline model. Code rejects any change to a number, unit, label or given, and
          then the original text is printed.
        </span>
      </label>
      <div className="buttons">
        <button
          type="button"
          className="primary"
          disabled={active || blocked.length > 0}
          onClick={() => start(`exams/${exam.id}/build`, { new_numbers: false, reword })}
        >
          {built ? 'Build again with the same numbers' : 'Build Set A and Set B'}
        </button>
        {built && (
          <button
            type="button"
            disabled={active || blocked.length > 0}
            onClick={() => start(`exams/${exam.id}/build`, { new_numbers: true, reword })}
          >
            Build with new numbers
          </button>
        )}
      </div>
      <ErrorBox error={error} title="Could not start the build." />
      <JobStatus job={job} waitedLong={waitedLong} runningText="Building and checking the sets…" />
    </div>
  )
}
