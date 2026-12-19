import { useState } from 'react'
import { api, type ApiError, type TemplateDetail, type TemplateRow, type TemplateStatus } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link } from '../router.tsx'

export function StatusTag({ status }: { status: TemplateStatus }) {
  const cls = status === 'approved' ? 'ok' : status === 'unapproved' ? '' : 'bad'
  const text = status === 'approved' ? 'Signed off' : status === 'unapproved' ? 'Not signed off' : 'Changed since sign-off'
  return <span className={`tag ${cls}`}>{text}</span>
}

function PassTag({ ok }: { ok: boolean }) {
  return <span className={`tag ${ok ? 'ok' : 'bad'}`}>{ok ? 'Pass' : 'Fail'}</span>
}

export default function TemplatesPage() {
  const list = useLoad<TemplateRow[]>('templates')
  return (
    <section>
      <h1>Problem templates</h1>
      <p className="muted">
        A template makes a new problem each time, with its solution, answers and wrong choices, all computed in code.
        It can go in an exam only after you sign it off.
      </p>
      {list.loading && <Loading what="templates" />}
      <ErrorBox error={list.error} title="Could not load the templates." />
      {list.data && (
        <table>
          <thead>
            <tr>
              <th scope="col">Template</th>
              <th scope="col">Topic</th>
              <th scope="col">Difficulty</th>
              <th scope="col">Your hand example</th>
              <th scope="col">Sign-off</th>
            </tr>
          </thead>
          <tbody>
            {list.data.map((t) => (
              <tr key={t.id}>
                <td>
                  <Link href={`/templates/${t.id}`}>{t.title}</Link>
                </td>
                <td>{t.topic}</td>
                <td>{t.difficulty}</td>
                <td>
                  <PassTag ok={t.hand_ok} />
                </td>
                <td>
                  <StatusTag status={t.status} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  )
}

export function TemplatePage({ id }: { id: string }) {
  const [seed, setSeed] = useState(1)
  const t = useLoad<TemplateDetail>(`templates/${id}?seed=${seed}`)
  const d = t.data
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/templates">Problem templates</Link>
      </nav>
      {t.loading && !d && <Loading what="the template" />}
      <ErrorBox error={t.error} title="Could not load the template." />
      {d && (
        <>
          <h1>{d.title}</h1>
          <p className="muted">
            {d.topic} · {d.difficulty} · <StatusTag status={d.status} />
          </p>
          <Signoff detail={d} onChange={t.reload} />

          <h2>Your hand example</h2>
          <p className="muted">
            Given: {Object.entries(d.hand.params).map(([k, v]) => `${k} = ${v}`).join(', ')}
          </p>
          <div className="split">
            <table>
              <thead>
                <tr>
                  <th scope="col">Answer</th>
                  <th scope="col" className="num">
                    Your value
                  </th>
                  <th scope="col" className="num">
                    Engine
                  </th>
                  <th scope="col">Result</th>
                </tr>
              </thead>
              <tbody>
                {d.hand.results.map((r) => (
                  <tr key={r.key}>
                    <td>{r.key}</td>
                    <td className="num">
                      {r.expected} {d.hand.units[r.key]}
                    </td>
                    <td className="num">
                      {r.engine.toFixed(4)} {d.hand.units[r.key]}
                    </td>
                    <td>
                      <PassTag ok={r.ok} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
            <img className="figure" src={`/api/templates/${d.id}/diagram?hand=1`} alt={`Diagram of the hand example for ${d.title}`} />
          </div>

          <h2>Limiting cases</h2>
          <ul className="checks">
            {d.limits.map((l) => (
              <li key={l.description}>
                <PassTag ok={l.ok} /> {l.description}
              </li>
            ))}
          </ul>

          <h2>Parameters</h2>
          <table>
            <thead>
              <tr>
                <th scope="col">Symbol</th>
                <th scope="col">Meaning</th>
                <th scope="col">Range</th>
                <th scope="col">Step</th>
              </tr>
            </thead>
            <tbody>
              {d.params.map((p) => (
                <tr key={p.name}>
                  <td>{p.name}</td>
                  <td>{p.label}</td>
                  <td>
                    {p.lo} to {p.hi} {p.unit}
                  </td>
                  <td>{p.step}</td>
                </tr>
              ))}
            </tbody>
          </table>

          <h2>Sample problem</h2>
          <div className="buttons">
            <span className="muted">Sample {d.seed}</span>
            <button type="button" onClick={() => setSeed((s) => s + 1)} disabled={t.loading}>
              {t.loading ? 'Making…' : 'Show another sample'}
            </button>
          </div>
          <p>{d.sample.text}</p>
          <img className="figure" src={`/api/templates/${d.id}/diagram?seed=${d.seed}`} alt={`Diagram of sample ${d.seed}`} />
          <ol className="parts" type="a">
            {d.sample.stages.map((s) => (
              <li key={s.target}>
                <p>
                  {s.question} <strong>Answer: {s.answer}</strong>
                </p>
                <ul className="choices">
                  {s.choices.map((c, i) => (
                    <li key={c.text}>
                      {String.fromCharCode(65 + i)}. {c.text}{' '}
                      {c.correct ? <span className="tag ok">correct</span> : <span className="muted">wrong: {c.why}</span>}
                    </li>
                  ))}
                </ul>
                <div className="work">
                  {s.work.map((w) => (
                    <p key={w}>{w}</p>
                  ))}
                </div>
              </li>
            ))}
          </ol>
          <div className="work">
            {d.sample.check.map((c) => (
              <p key={c}>{c}</p>
            ))}
          </div>
        </>
      )}
    </section>
  )
}

function Signoff({ detail, onChange }: { detail: TemplateDetail; onChange: () => Promise<void> }) {
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function act(action: 'approve' | 'withdraw') {
    if (action === 'approve' && !window.confirm(`Sign off “${detail.title}”? It can then be used in exams.`)) return
    setBusy(true)
    setError(null)
    try {
      await api(`templates/${detail.id}/${action}`, { json: {} })
      await onChange()
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  return (
    <div className="panel">
      {detail.status === 'approved' ? (
        <>
          <p>Signed off {when(detail.approved_at)}. Any change to this template’s code withdraws the sign-off.</p>
          <button type="button" onClick={() => act('withdraw')} disabled={busy}>
            Withdraw sign-off
          </button>
        </>
      ) : (
        <>
          <p>
            {detail.status === 'changed since sign-off'
              ? 'The code changed after you signed it off, so it is out of exams until you check it again.'
              : 'Check your hand example, the limiting cases and a few samples below. Signing off lets this template appear in exams.'}
          </p>
          {detail.self_test.length > 0 && (
            <ul className="error">
              {detail.self_test.map((m) => (
                <li key={m}>{m}</li>
              ))}
            </ul>
          )}
          <button type="button" className="primary" onClick={() => act('approve')} disabled={busy || detail.self_test.length > 0}>
            Sign off this template
          </button>
        </>
      )}
      <ErrorBox error={error} />
    </div>
  )
}
