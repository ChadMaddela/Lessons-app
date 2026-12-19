import { ErrorBox, Loading, useLoad, when } from '../common.tsx'
import { BudgetLine, type Budget, type Source } from './DraftPage.tsx'

type Row = {
  id: number
  created_at: string
  service: string
  kind: string
  lesson_id: number | null
  status: 'sent' | 'cached' | 'refused' | 'failed' | 'waiting'
  reason: string
  fields: Record<string, { label: string; items: number; chars: number }>
  bytes_out: number
  bytes_in: number
  http_status: number | null
  model: string
}

const STATUS_TAG: Record<Row['status'], string> = { sent: 'tag', cached: 'tag ok', refused: 'tag bad', failed: 'tag bad', waiting: 'tag note' }

export function OutgoingPage() {
  const log = useLoad<{ budget: Budget; rows: Row[] }>('outgoing')
  return (
    <section>
      <h1>Outgoing log</h1>
      <p className="muted">
        Every request the app made or refused, newest first. Only field names, labels and sizes are kept, never the text. Cached
        answers did not use the internet.
      </p>
      {log.loading && <Loading what="the log" />}
      <ErrorBox error={log.error} title="Could not load the log." />
      {log.data && <BudgetLine b={log.data.budget} />}
      {log.data && log.data.rows.length === 0 && <p className="empty">Nothing has been sent.</p>}
      {log.data && log.data.rows.length > 0 && (
        <div className="tablewrap">
          <table>
            <caption className="sr-only">Outgoing requests</caption>
            <thead>
              <tr>
                <th scope="col">When</th>
                <th scope="col">Service</th>
                <th scope="col">Request</th>
                <th scope="col">Lesson</th>
                <th scope="col">Status</th>
                <th scope="col">Fields (label, items, characters)</th>
                <th scope="col">Bytes out / in</th>
              </tr>
            </thead>
            <tbody>
              {log.data.rows.map((r) => (
                <tr key={r.id}>
                  <td>{when(r.created_at)}</td>
                  <td>
                    {r.service}
                    {r.model && <div className="muted">{r.model}</div>}
                  </td>
                  <td>{r.kind}</td>
                  <td>{r.lesson_id ?? ''}</td>
                  <td>
                    <span className={STATUS_TAG[r.status]}>{r.status}</span>
                    {r.http_status && <span className="muted"> {r.http_status}</span>}
                    {r.reason && <div className="muted">{r.reason}</div>}
                  </td>
                  <td>
                    {Object.entries(r.fields).map(([name, f]) => (
                      <div key={name}>
                        {name}: {f.label}, {f.items}, {f.chars}
                      </div>
                    ))}
                  </td>
                  <td>
                    {r.bytes_out} / {r.bytes_in}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  )
}

export function SourcesPage() {
  const list = useLoad<{ sources: Source[] }>('sources')
  return (
    <section>
      <h1>Sources</h1>
      <p className="muted">
        Each source with its licence and credit line. Web sources come only from the open-source sites. LibreTexts licences vary by
        page: a page that is not an OpenStax copy stays marked non-commercial until you check it.
      </p>
      {list.loading && <Loading what="the sources" />}
      <ErrorBox error={list.error} title="Could not load the sources." />
      {list.data && list.data.sources.length === 0 && <p className="empty">No sources yet. Drafting a lesson finds them.</p>}
      {list.data && list.data.sources.length > 0 && (
        <div className="tablewrap">
          <table>
            <caption className="sr-only">Sources</caption>
            <thead>
              <tr>
                <th scope="col">Title</th>
                <th scope="col">Publisher</th>
                <th scope="col">Licence</th>
                <th scope="col">Credit line</th>
                <th scope="col">Label</th>
              </tr>
            </thead>
            <tbody>
              {list.data.sources.map((s) => (
                <tr key={s.id}>
                  <td>
                    <a href={s.url} target="_blank" rel="noreferrer">{s.title}</a>
                  </td>
                  <td>{s.publisher}</td>
                  <td>
                    {s.licence}
                    {s.noncommercial && <span className="tag bad">non-commercial or unchecked</span>}
                    {s.licence_note && <div className="muted">{s.licence_note}</div>}
                  </td>
                  <td>{s.credit}</td>
                  <td>
                    <span className="tag">{s.label}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </section>
  )
}
