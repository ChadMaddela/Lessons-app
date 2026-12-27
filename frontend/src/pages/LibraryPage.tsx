// Library (Chad's own files), one file's pages, page matches for a lesson, and the citation check.
import { useEffect, useRef, useState, type FormEvent } from 'react'
import { ApiError, api } from '../api.ts'
import { ErrorBox, Loading, asError, useLoad, when } from '../common.tsx'
import { Link, navigate } from '../router.tsx'

type Kind = 'book' | 'deck' | 'module' | 'exam'
type Author = { family: string; given: string }
type Doc = {
  id: number
  kind: Kind
  file_type: string
  filename: string
  size: number
  label: 'open' | 'private' | 'no_ai'
  title: string
  authors: Author[]
  year: number | null
  edition: string
  publisher: string
  licence: string
  credit: string
  page_offset: number | null
  offset_from: number | null
  status: 'queued' | 'indexing' | 'ready' | 'failed'
  pages_total: number
  pages_ocr: number
  pages_empty: number
  label_source: string
  message: string
  created_at: string
  indexed_at: string | null
}
type PageRow = {
  id: number
  doc_id: number
  number: number
  printed: string
  printed_source: string
  ocr: boolean
  chars: number
  label: string
  has_image: boolean
  title?: string
  text?: string
}
type LibraryData = { docs: Doc[]; ocr_available: boolean; max_mb: number }

const KIND_NAMES: Record<Kind, string> = { book: 'Textbook PDF', deck: 'Old deck', module: 'Module', exam: 'Past exam' }
const ACCEPT: Record<Kind, string> = { book: '.pdf', deck: '.pptx', module: '.pdf,.docx', exam: '.pdf,.docx' }

function busyDocs(docs: Doc[]) {
  return docs.some((d) => d.status === 'queued' || d.status === 'indexing')
}

/** Reload every two seconds while `active` is true (files being indexed by the worker). */
function usePoll(active: boolean, reload: () => Promise<void>) {
  useEffect(() => {
    if (!active) return
    const t = window.setInterval(() => void reload(), 2000)
    return () => window.clearInterval(t)
  }, [active, reload])
}

function authorsText(a: Author[]) {
  return a.map((x) => (x.given ? `${x.family}, ${x.given}` : x.family)).join('; ')
}

export default function LibraryPage() {
  const lib = useLoad<LibraryData>('library')
  const d = lib.data
  usePoll(!!d && busyDocs(d.docs), lib.reload)
  return (
    <section>
      <h1>Library</h1>
      <p className="muted">
        Your own textbooks, old decks, modules and past exams. Files stay on this PC, start as <span className="tag">private</span>, and are
        read page by page with no AI. Textbook pages can then be suggested as “See also” for a lesson’s claims.
        <Link href="/citation-check"> Citation check</Link>
      </p>
      {lib.loading && <Loading what="the library" />}
      <ErrorBox error={lib.error} title="Could not load the library." />
      {d && (
        <>
          {!d.ocr_available && (
            <p className="warn" role="note">
              Tesseract OCR is not installed, so scanned pages cannot be read yet. Pages with a text layer work now.
            </p>
          )}
          <AddFile maxMb={d.max_mb} onDone={lib.reload} />
          {d.docs.length === 0 ? (
            <p className="empty">No files yet. Add a textbook PDF above.</p>
          ) : (
            <div className="tablewrap">
              <table>
                <caption className="sr-only">Library files</caption>
                <thead>
                  <tr>
                    <th scope="col">Title</th>
                    <th scope="col">Kind</th>
                    <th scope="col">Label</th>
                    <th scope="col">Pages</th>
                    <th scope="col">Page numbers</th>
                    <th scope="col">State</th>
                  </tr>
                </thead>
                <tbody>
                  {d.docs.map((doc) => (
                    <tr key={doc.id}>
                      <td>
                        <Link href={`/library/${doc.id}`}>{doc.title}</Link>
                      </td>
                      <td>{KIND_NAMES[doc.kind]}</td>
                      <td>
                        <span className="tag">{doc.label}</span>
                      </td>
                      <td className="num">
                        {doc.pages_total}
                        {doc.pages_ocr > 0 && <span className="muted"> ({doc.pages_ocr} by OCR)</span>}
                      </td>
                      <td>{doc.page_offset !== null ? 'set by you' : doc.label_source || '—'}</td>
                      <td>
                        <span className={`tag ${doc.status === 'ready' ? 'ok' : doc.status === 'failed' ? 'bad' : 'note'}`}>{doc.status}</span>
                        {doc.message && <span className="warn"> {doc.message}</span>}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </>
      )}
    </section>
  )
}

function AddFile({ maxMb, onDone }: { maxMb: number; onDone: () => Promise<void> }) {
  const [kind, setKind] = useState<Kind>('book')
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)

  async function submit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const formEl = e.currentTarget
    const form = new FormData(formEl)
    const file = form.get('file')
    if (!(file instanceof File) || file.size === 0) {
      setError(new ApiError(0, 'Choose a file first.'))
      return
    }
    setBusy(true)
    setError(null)
    try {
      await api('library', { form })
      formEl.reset()
      await onDone()
    } catch (err) {
      setError(asError(err))
    } finally {
      setBusy(false)
    }
  }

  return (
    <form className="panel" onSubmit={submit} aria-labelledby="add-file">
      <h2 id="add-file">Add a file</h2>
      <p className="muted">
        Up to {maxMb} MB. The details you type here are used to write the reference; nothing is guessed.
      </p>
      <div className="fields">
        <label>
          Kind
          <select name="kind" value={kind} onChange={(e) => setKind(e.target.value as Kind)}>
            {(Object.keys(KIND_NAMES) as Kind[]).map((k) => (
              <option key={k} value={k}>
                {KIND_NAMES[k]}
              </option>
            ))}
          </select>
        </label>
        <label>
          File ({ACCEPT[kind]})
          <input name="file" type="file" accept={ACCEPT[kind]} />
        </label>
        <label>
          Title
          <input name="title" required maxLength={300} placeholder="Engineering Mechanics: Statics" />
        </label>
        <label>
          Authors (Family, Given; …)
          <input name="authors" maxLength={500} placeholder="Hibbeler, Russell C." />
        </label>
        <label>
          Year
          <input name="year" type="number" min={1500} max={2100} />
        </label>
        <label>
          Edition
          <input name="edition" maxLength={40} placeholder="14th" />
        </label>
        <label>
          Publisher
          <input name="publisher" maxLength={120} />
        </label>
        <label>
          Licence
          <input name="licence" maxLength={80} defaultValue="All rights reserved" />
        </label>
        <label>
          Label
          <select name="label" defaultValue="private">
            <option value="private">private</option>
            <option value="no_ai">no_ai</option>
            <option value="open">open</option>
          </select>
        </label>
      </div>
      <div className="buttons">
        <button type="submit" className="primary" disabled={busy}>
          {busy ? 'Adding…' : 'Add and index'}
        </button>
      </div>
      <ErrorBox error={error} title="Could not add the file." />
    </form>
  )
}

type DocData = { doc: Doc; pages: PageRow[] }

export function LibraryDocPage({ id }: { id: number }) {
  const load = useLoad<DocData>(`library/${id}`)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  const [shown, setShown] = useState<number | null>(null)
  const d = load.data
  usePoll(!!d && busyDocs([d.doc]), load.reload)

  async function act(action: () => Promise<unknown>) {
    setBusy(true)
    setError(null)
    try {
      await action()
      await load.reload()
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  async function save(e: FormEvent<HTMLFormElement>) {
    e.preventDefault()
    const f = new FormData(e.currentTarget)
    const num = (k: string) => (String(f.get(k) ?? '').trim() === '' ? null : Number(f.get(k)))
    const authors = String(f.get('authors') ?? '')
      .split(';')
      .map((p) => p.trim())
      .filter(Boolean)
      .map((p) => {
        const [family, ...rest] = p.split(',')
        return { family: family.trim(), given: rest.join(',').trim() }
      })
    await act(() =>
      api(`library/${id}`, {
        method: 'PUT',
        json: {
          title: f.get('title'),
          authors,
          year: num('year'),
          edition: f.get('edition'),
          publisher: f.get('publisher'),
          licence: f.get('licence'),
          credit: f.get('credit'),
          label: f.get('label'),
          page_offset: num('page_offset'),
          offset_from: num('offset_from'),
        },
      }),
    )
  }

  async function remove() {
    if (!window.confirm('Remove this file from the library index? The file itself stays in its folder.')) return
    await act(async () => {
      await api(`library/${id}`, { method: 'DELETE' })
      navigate('/library')
    })
  }

  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/library">Library</Link>
      </nav>
      {load.loading && <Loading what="the file" />}
      <ErrorBox error={load.error} title="Could not load the file." />
      {d && (
        <>
          <h1>{d.doc.title}</h1>
          <p className="muted">
            {KIND_NAMES[d.doc.kind]} · <span className="tag">{d.doc.label}</span> · <code>{d.doc.filename}</code> · added {when(d.doc.created_at)}
            {d.doc.indexed_at && <> · indexed {when(d.doc.indexed_at)}</>}
          </p>
          <p>
            <span className={`tag ${d.doc.status === 'ready' ? 'ok' : d.doc.status === 'failed' ? 'bad' : 'note'}`}>{d.doc.status}</span>
            {d.doc.pages_total} pages{d.doc.pages_ocr > 0 && `, ${d.doc.pages_ocr} read by OCR`}
            {d.doc.pages_empty > 0 && `, ${d.doc.pages_empty} with no text`}.{' '}
            {d.doc.message && <span className="warn">{d.doc.message}</span>}
          </p>
          <form className="panel" onSubmit={save} aria-labelledby="doc-details" key={`${d.doc.id}-${d.doc.indexed_at}`}>
            <h2 id="doc-details">Details and page numbers</h2>
            <div className="fields">
              <label>
                Title
                <input name="title" required maxLength={300} defaultValue={d.doc.title} />
              </label>
              <label>
                Authors (Family, Given; …)
                <input name="authors" maxLength={500} defaultValue={authorsText(d.doc.authors)} />
              </label>
              <label>
                Year
                <input name="year" type="number" min={1500} max={2100} defaultValue={d.doc.year ?? ''} />
              </label>
              <label>
                Edition
                <input name="edition" maxLength={40} defaultValue={d.doc.edition} />
              </label>
              <label>
                Publisher
                <input name="publisher" maxLength={120} defaultValue={d.doc.publisher} />
              </label>
              <label>
                Licence
                <input name="licence" maxLength={80} defaultValue={d.doc.licence} />
              </label>
              <label>
                Credit line
                <input name="credit" maxLength={300} defaultValue={d.doc.credit} />
              </label>
              <label>
                Label
                <select name="label" defaultValue={d.doc.label}>
                  <option value="private">private</option>
                  <option value="no_ai">no_ai</option>
                  <option value="open">open</option>
                </select>
              </label>
              <label>
                Printed page = PDF page + (offset)
                <input name="page_offset" type="number" defaultValue={d.doc.page_offset ?? ''} placeholder="e.g. -14" />
              </label>
              <label>
                …from PDF page
                <input name="offset_from" type="number" min={1} defaultValue={d.doc.offset_from ?? ''} placeholder="e.g. 15" />
              </label>
            </div>
            <p className="muted">
              Page numbers were read {d.doc.page_offset !== null ? 'from your offset' : d.doc.label_source === 'pdf' ? "from the PDF's own page labels" : d.doc.label_source === 'detected' ? 'from numbers printed on the pages' : 'nowhere (none found)'}.
              If they are wrong, look at a page below, then set the offset. Leave both offset boxes empty to read them from the file again.
            </p>
            <div className="buttons">
              <button type="submit" className="primary" disabled={busy}>
                Save
              </button>
              <button type="button" disabled={busy} onClick={() => act(() => api(`library/${id}/reindex`, { json: {} }))}>
                Index again
              </button>
              <button type="button" disabled={busy} onClick={remove}>
                Remove from library
              </button>
            </div>
            <ErrorBox error={error} />
          </form>
          <h2>Pages</h2>
          {d.pages.length === 0 ? (
            <p className="empty">No pages indexed yet.</p>
          ) : (
            <div className="tablewrap">
              <table>
                <caption className="sr-only">Pages and their printed numbers</caption>
                <thead>
                  <tr>
                    <th scope="col">{d.doc.file_type === 'pptx' ? 'Slide' : d.doc.file_type === 'docx' ? 'Part' : 'PDF page'}</th>
                    <th scope="col">Printed page</th>
                    <th scope="col">Read from</th>
                    <th scope="col">Characters</th>
                    <th scope="col">View</th>
                  </tr>
                </thead>
                <tbody>
                  {d.pages.map((p) => (
                    <tr key={p.id}>
                      <td className="num">{p.number}</td>
                      <td>{p.printed || <span className="muted">none</span>}</td>
                      <td>
                        {p.printed_source}
                        {p.ocr && <span className="tag note">OCR</span>}
                      </td>
                      <td className="num">{p.chars}</td>
                      <td>
                        <button type="button" onClick={() => setShown(shown === p.id ? null : p.id)} aria-expanded={shown === p.id}>
                          {shown === p.id ? 'Hide' : 'Show'}
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          {shown !== null && <PageView pageId={shown} />}
        </>
      )}
    </section>
  )
}

/** One page: its image (PDFs) and the text that was indexed. */
function PageView({ pageId }: { pageId: number }) {
  const load = useLoad<{ page: PageRow; doc: Doc }>(`library/pages/${pageId}`)
  const p = load.data?.page
  const box = useRef<HTMLDivElement>(null)
  useEffect(() => {
    if (p) box.current?.scrollIntoView({ block: 'start' })
  }, [p])
  return (
    <div className="panel" aria-live="polite" ref={box}>
      {load.loading && <Loading what="the page" />}
      <ErrorBox error={load.error} />
      {p && (
        <>
          <h3>
            {load.data?.doc.title}: {p.label} (PDF page {p.number})
          </h3>
          <div className="split">
            {p.has_image ? (
              <img className="figure" style={{ maxHeight: '40rem' }} src={`/api/library/pages/${p.id}/image`} alt={`Page ${p.label}`} />
            ) : (
              <p className="muted">No image for this kind of file.</p>
            )}
            <pre className="mono" style={{ whiteSpace: 'pre-wrap', maxHeight: '40rem', overflow: 'auto' }}>
              {p.text || '(no text)'}
            </pre>
          </div>
        </>
      )}
    </div>
  )
}

type Match = {
  id: number
  claim_id: string
  rank: number
  score: number
  status: 'suggested' | 'accepted' | 'rejected'
  checked: '' | 'right' | 'wrong'
  page: PageRow & { title: string }
}
type ClaimRow = { id: string; text: string; matches: Match[]; accepted: number }
type PagesData = {
  lesson: { id: number; week: number; title: string; course_id: number; spec_version: number; label: string }
  from: 'draft' | 'spec' | 'none'
  claims: ClaimRow[]
  books: number
  spec_pages: number
  applied?: { spec_version: number; pages: number }
}

export function LessonPagesPage({ lessonId }: { lessonId: number }) {
  const load = useLoad<PagesData>(`lessons/${lessonId}/pages`)
  const [data, setData] = useState<PagesData | null>(null)
  const [error, setError] = useState<ApiError | null>(null)
  const [busy, setBusy] = useState(false)
  const [note, setNote] = useState('')
  const d = data ?? load.data

  async function run(action: () => Promise<PagesData>, done?: (p: PagesData) => string) {
    setBusy(true)
    setError(null)
    try {
      const p = await action()
      setData(p)
      setNote(done ? done(p) : '')
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  async function decide(m: Match, status: Match['status']) {
    setError(null)
    try {
      await api(`page-matches/${m.id}`, { method: 'PUT', json: { status } })
      setData(await api<PagesData>(`lessons/${lessonId}/pages`))
    } catch (e) {
      setError(asError(e))
    }
  }

  const accepted = d ? d.claims.reduce((n, c) => n + c.accepted, 0) : 0
  const withSuggestions = d ? d.claims.filter((c) => c.matches.length > 0).length : 0
  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/">Courses</Link>
        {d && (
          <>
            {' › '}
            <Link href={`/courses/${d.lesson.course_id}`}>Course</Link>
            {' › '}
            <Link href={`/lessons/${d.lesson.id}`}>Week {d.lesson.week}</Link>
          </>
        )}
      </nav>
      {load.loading && !d && <Loading what="the claims" />}
      <ErrorBox error={load.error} title="Could not load the claims." />
      {d && (
        <>
          <h1>Book pages for week {d.lesson.week}: {d.lesson.title}</h1>
          <p className="muted">
            Claims come from {d.from === 'draft' ? 'the draft under review' : d.from === 'spec' ? `the lesson spec (v${d.lesson.spec_version})` : 'nowhere yet'}.
            Pages are found by word search in your {d.books} indexed textbook{d.books === 1 ? '' : 's'}, with no AI. Accept a page only if it supports
            the claim; accepted pages are listed as “See also” with their printed page number.
          </p>
          <div className="buttons">
            <button type="button" className="primary" disabled={busy || d.claims.length === 0 || d.books === 0}
              onClick={() => run(() => api<PagesData>(`lessons/${lessonId}/pages`, { json: {} }), (p) => `Suggestions ready for ${p.claims.filter((c) => c.matches.length).length} of ${p.claims.length} claims.`)}>
              {busy ? 'Searching…' : 'Find pages'}
            </button>
            {d.from === 'spec' && (
              <button type="button" disabled={busy || accepted === 0}
                onClick={() => run(() => api<PagesData>(`lessons/${lessonId}/pages/apply`, { json: {} }), (p) => `Saved spec v${p.applied?.spec_version} with ${p.applied?.pages} See also page(s). Build the slides again to see them.`)}>
                Add accepted pages to the slides
              </button>
            )}
            {d.from === 'draft' && accepted > 0 && <span className="muted">Accepted pages go into the slides when you approve the draft.</span>}
          </div>
          {note && (
            <p className="okline" role="status">
              {note}
            </p>
          )}
          <ErrorBox error={error} />
          <p className="muted">
            {d.claims.length} claims · {withSuggestions} with suggestions · {accepted} pages accepted · {d.spec_pages} in the current spec
          </p>
          {d.books === 0 && <p className="empty">No textbook is indexed yet. Add one in the <Link href="/library">Library</Link>.</p>}
          {d.claims.map((c) => (
            <ClaimBlock key={c.id} claim={c} onDecide={decide} />
          ))}
        </>
      )}
    </section>
  )
}

function ClaimBlock({ claim, onDecide }: { claim: ClaimRow; onDecide: (m: Match, s: Match['status']) => void }) {
  const [picked, setOpen] = useState<number | null>(null)
  const open = claim.matches.some((m) => m.id === picked) ? picked : (claim.matches.find((m) => m.status !== 'rejected') ?? claim.matches[0])?.id
  const shown = claim.matches.find((m) => m.id === open)
  return (
    <div className="panel">
      <h2 style={{ fontSize: '1rem' }}>
        <span className="tag">{claim.id}</span> {claim.text}
      </h2>
      {claim.matches.length === 0 ? (
        <p className="warn">No page found yet: this claim stays flagged as having no book page.</p>
      ) : (
        <div className="split">
          <div>
            {shown && shown.page.has_image && (
              <img className="figure" style={{ maxHeight: '36rem' }} src={`/api/library/pages/${shown.page.id}/image`}
                alt={`${shown.page.title}, page ${shown.page.label}`} />
            )}
          </div>
          <ul className="choices" aria-label={`Pages suggested for claim ${claim.id}`}>
            {claim.matches.map((m) => (
              <li key={m.id}>
                <button type="button" onClick={() => setOpen(m.id)} aria-pressed={open === m.id}>
                  {m.rank}. {m.page.title}, {m.page.label.startsWith('PDF') ? m.page.label : `p. ${m.page.label}`}
                </button>{' '}
                <span className={`tag ${m.status === 'accepted' ? 'ok' : m.status === 'rejected' ? 'bad' : ''}`}>{m.status}</span>
                <div className="rowbuttons">
                  <button type="button" disabled={m.status === 'accepted'} onClick={() => onDecide(m, 'accepted')}>
                    Accept
                  </button>
                  <button type="button" disabled={m.status === 'rejected'} onClick={() => onDecide(m, 'rejected')}>
                    Reject
                  </button>
                  {m.status !== 'suggested' && (
                    <button type="button" onClick={() => onDecide(m, 'suggested')}>
                      Undo
                    </button>
                  )}
                </div>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}

type CheckData = { accepted: number; sample: (Match & { claim_text: string; lesson: { id: number; title: string; week: number } })[]; target: number; right: number; wrong: number }

export function CitationCheckPage() {
  const load = useLoad<CheckData>('citation-check')
  const [error, setError] = useState<ApiError | null>(null)
  const d = load.data

  async function mark(id: number, checked: Match['checked']) {
    setError(null)
    try {
      await api(`page-matches/${id}`, { method: 'PUT', json: { checked } })
      await load.reload()
    } catch (e) {
      setError(asError(e))
    }
  }

  return (
    <section>
      <nav aria-label="Breadcrumb" className="crumbs">
        <Link href="/library">Library</Link>
      </nav>
      <h1>Citation check</h1>
      <p className="muted">
        A random sample of up to 20 accepted citations. Open each page and mark whether the printed page number is right and the page supports the
        claim.
      </p>
      {load.loading && <Loading what="the sample" />}
      <ErrorBox error={load.error ?? error} />
      {d && (
        <>
          <p>
            {d.accepted} accepted citations · sample of {d.sample.length} · <span className="okline">{d.right} right</span> ·{' '}
            <span className="warn">{d.wrong} wrong</span> · {d.sample.length - d.right - d.wrong} not checked
          </p>
          {d.sample.length < d.target && <p className="empty">Accept at least {d.target} pages across your lessons to get a full sample.</p>}
          {d.sample.map((m) => (
            <div className="panel" key={m.id}>
              <h2 style={{ fontSize: '1rem' }}>
                Week {m.lesson.week}: {m.lesson.title} · <span className="tag">{m.claim_id}</span>
              </h2>
              <p>{m.claim_text}</p>
              <div className="split">
                {m.page.has_image ? (
                  <img className="figure" style={{ maxHeight: '36rem' }} src={`/api/library/pages/${m.page.id}/image`} alt={`${m.page.title}, page ${m.page.label}`} />
                ) : (
                  <span />
                )}
                <div>
                  <p>
                    Cited as <strong>{m.page.title}, {m.page.label.startsWith('PDF') ? m.page.label : `p. ${m.page.label}`}</strong> (PDF page {m.page.number})
                  </p>
                  <div className="rowbuttons">
                    <button type="button" aria-pressed={m.checked === 'right'} onClick={() => mark(m.id, 'right')}>
                      Right
                    </button>
                    <button type="button" aria-pressed={m.checked === 'wrong'} onClick={() => mark(m.id, 'wrong')}>
                      Wrong
                    </button>
                    {m.checked && (
                      <button type="button" onClick={() => mark(m.id, '')}>
                        Clear
                      </button>
                    )}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </>
      )}
    </section>
  )
}
