import { useState } from 'react'
import { api, type ApiError, type Item, type Slide, type Spec } from '../api.ts'
import { ErrorBox, asError } from '../common.tsx'

const LAYOUT_NAMES: Record<string, string> = {
  title: 'Title',
  section: 'Section',
  content: 'Text',
  content_diagram: 'Text + diagram',
  problem: 'Worked problem (4 slides)',
  summary: 'Summary',
  references: 'References',
}

/** Edit slide text and notes. Saving stores the whole spec as the next version; build afterwards. */
export default function SlideEditor({ lessonId, spec, onSaved }: { lessonId: number; spec: Spec; onSaved: () => Promise<void> }) {
  const [index, setIndex] = useState(0)
  const [draft, setDraft] = useState<Slide>(() => structuredClone(spec.slides[0]))
  const [dirty, setDirty] = useState(false)
  const [error, setError] = useState<ApiError | null>(null)
  const [saved, setSaved] = useState('')
  const [busy, setBusy] = useState(false)

  // A new spec version (saved here or imported) replaces the draft with the stored slide.
  const [seenVersion, setSeenVersion] = useState(spec.spec_version)
  if (seenVersion !== spec.spec_version) {
    const i = Math.min(index, spec.slides.length - 1)
    setSeenVersion(spec.spec_version)
    setIndex(i)
    setDraft(structuredClone(spec.slides[i]))
    setDirty(false)
  }

  function choose(i: number) {
    if (dirty && !window.confirm('Discard your unsaved changes to this slide?')) return
    setIndex(i)
    setDraft(structuredClone(spec.slides[i]))
    setDirty(false)
    setError(null)
    setSaved('')
  }

  function change(next: Partial<Slide>) {
    setDraft((d) => ({ ...d, ...next }))
    setDirty(true)
    setSaved('')
  }

  function changeItem(i: number, next: Item | null) {
    const body = [...(draft.body ?? [])]
    if (next === null) body.splice(i, 1)
    else body[i] = next
    change({ body })
  }

  function moveItem(i: number, by: -1 | 1) {
    const body = [...(draft.body ?? [])]
    const j = i + by
    if (j < 0 || j >= body.length) return
    ;[body[i], body[j]] = [body[j], body[i]]
    change({ body })
  }

  async function save() {
    setBusy(true)
    setError(null)
    const slides = spec.slides.map((s, i) => (i === index ? draft : s))
    try {
      const r = await api<{ spec_version: number }>(`lessons/${lessonId}/spec`, {
        method: 'PUT',
        json: { spec: { ...spec, slides }, base_version: spec.spec_version, note: `edited slide ${index + 1}: ${draft.title}`.slice(0, 120) },
      })
      setDirty(false)
      setSaved(`Saved as spec v${r.spec_version}. Press Build slides to make the next deck version.`)
      await onSaved()
    } catch (e) {
      setError(asError(e))
    } finally {
      setBusy(false)
    }
  }

  const isProblem = draft.layout === 'problem'
  return (
    <div>
      <h2>Slides</h2>
      <p className="muted">
        Edit the text of a slide, then save. The deck adds the solved numbers, diagrams and split slides when it builds,
        so a worked problem here becomes four slides in the deck.
      </p>
      <div className="editor">
        <ol className="slidelist" aria-label="Slides in the spec">
          {spec.slides.map((s, i) => (
            <li key={s.id}>
              <button type="button" className={i === index ? 'current' : ''} aria-current={i === index ? 'true' : undefined} onClick={() => choose(i)}>
                <span className="slideno">{i + 1}</span> {s.title}
                <span className="layout">{LAYOUT_NAMES[s.layout] ?? s.layout}</span>
              </button>
            </li>
          ))}
        </ol>
        <div className="panel slideform" aria-label={`Editing slide ${index + 1}`}>
          <h3>
            Slide {index + 1} <span className="muted">· {LAYOUT_NAMES[draft.layout] ?? draft.layout} · {draft.minutes} min</span>
          </h3>
          <label>
            Title
            <input value={draft.title} onChange={(e) => change({ title: e.target.value })} />
          </label>
          {(draft.subtitle != null || draft.layout === 'section') && (
            <label>
              Subtitle
              <input value={draft.subtitle ?? ''} onChange={(e) => change({ subtitle: e.target.value || null })} />
            </label>
          )}
          {draft.layout !== 'title' && draft.layout !== 'references' && (
            <fieldset>
              <legend>{isProblem ? 'Problem statement' : 'Points'}</legend>
              {(draft.body ?? []).map((item, i) => (
                <ItemRow key={i} n={i + 1} item={item} last={i === (draft.body?.length ?? 0) - 1}
                  onChange={(next) => changeItem(i, next)} onMove={(by) => moveItem(i, by)} />
              ))}
              <div className="buttons">
                <button type="button" onClick={() => change({ body: [...(draft.body ?? []), { text: '' }] })}>
                  Add point
                </button>
                <button type="button" onClick={() => change({ body: [...(draft.body ?? []), { eq: '' }] })}>
                  Add equation
                </button>
              </div>
            </fieldset>
          )}
          <label>
            Speaker notes
            <textarea rows={4} value={draft.notes} onChange={(e) => change({ notes: e.target.value })} />
          </label>
          {isProblem &&
            (draft.stage_notes ?? []).map((note, i) => (
              <label key={i}>
                Speaker notes, stage {i + 1}
                <textarea rows={3} value={note} onChange={(e) => {
                  const stage_notes = [...(draft.stage_notes ?? [])]
                  stage_notes[i] = e.target.value
                  change({ stage_notes })
                }} />
              </label>
            ))}
          <ErrorBox error={error} title="Not saved." />
          <div className="buttons" aria-live="polite">
            <button type="button" className="primary" onClick={save} disabled={!dirty || busy}>
              {busy ? 'Saving…' : 'Save as new spec version'}
            </button>
            <button type="button" onClick={() => choose(index)} disabled={!dirty || busy}>
              Discard changes
            </button>
            {saved && <span className="okline">{saved}</span>}
          </div>
        </div>
      </div>
    </div>
  )
}

function ItemRow({ n, item, last, onChange, onMove }: {
  n: number
  item: Item
  last: boolean
  onChange: (next: Item | null) => void
  onMove: (by: -1 | 1) => void
}) {
  const isEq = item.eq !== undefined && item.eq !== null
  const value = (isEq ? item.eq : item.text) ?? ''
  const label = isEq ? `Equation ${n} (LaTeX)` : `Point ${n}`
  return (
    <div className={`itemrow ${item.level ? 'sub' : ''}`}>
      <label className="grow">
        {label}
        {isEq ? (
          <input className="mono" value={value} onChange={(e) => onChange({ ...item, eq: e.target.value })} />
        ) : (
          <textarea rows={2} value={value} onChange={(e) => onChange({ ...item, text: e.target.value })} />
        )}
      </label>
      <label className="check">
        <input type="checkbox" checked={!!item.level} onChange={(e) => onChange({ ...item, level: e.target.checked ? 1 : 0 })} />
        Sub-point
      </label>
      <div className="rowbuttons">
        <button type="button" onClick={() => onMove(-1)} disabled={n === 1} aria-label={`Move ${label} up`}>
          Up
        </button>
        <button type="button" onClick={() => onMove(1)} disabled={last} aria-label={`Move ${label} down`}>
          Down
        </button>
        <button type="button" onClick={() => onChange(null)} aria-label={`Remove ${label}`}>
          Remove
        </button>
      </div>
    </div>
  )
}
