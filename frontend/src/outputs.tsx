// The table of generated files (decks, exams, keys): version, state, approval, open, download, approve.
import { useState } from 'react'
import { api, type ApiError, type Output } from './api.ts'
import { ErrorBox, asError, when } from './common.tsx'

const STATE_TEXT: Record<Output['state'], string> = {
  unchanged: 'As built',
  edited: 'Edited by you',
  missing: 'Missing from folder',
}

export default function Outputs({ outputs, onChange, showSlides = false }: {
  outputs: Output[]
  onChange: () => Promise<void>
  showSlides?: boolean
}) {
  const [error, setError] = useState<ApiError | null>(null)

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
    <>
      <ErrorBox error={error} />
      <table>
        <thead>
          <tr>
            <th scope="col">File</th>
            <th scope="col">Built</th>
            {showSlides && (
              <>
                <th scope="col" className="num">
                  From spec
                </th>
                <th scope="col" className="num">
                  Slides
                </th>
              </>
            )}
            <th scope="col">State</th>
            <th scope="col">Approval</th>
            <th scope="col">
              <span className="sr-only">Actions</span>
            </th>
          </tr>
        </thead>
        <tbody>
          {outputs.map((o) => (
            <tr key={o.id}>
              <td>{o.filename}</td>
              <td>{when(o.created_at)}</td>
              {showSlides && (
                <>
                  <td className="num">v{o.spec_version}</td>
                  <td className="num">{o.slide_count}</td>
                </>
              )}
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
    </>
  )
}
