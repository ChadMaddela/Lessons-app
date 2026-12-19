// Calls to the Django API. Every change sends Django's CSRF token from its cookie.

export type Course = {
  id: number
  name: string
  code: string
  term: string
  minutes_per_class: number
  folder: string
  lesson_count: number
  instructor: string
  weeks: number
}

export type LessonRow = {
  id: number
  week: number
  title: string
  label: 'open' | 'private' | 'no_ai'
  spec_version: number
  folder: string
  latest_slides: { version: number; approved: boolean } | null
  outline_state: OutlineState
}

export type OutlineState = 'none' | 'draft' | 'approved' | 'changed since approval'

export type RowKind = 'lesson' | 'exam' | 'other'

export type SyllabusRow = {
  id: string
  week_from: number | null
  week_to: number | null
  kind: RowKind
  topic: string
  subtopics: string[]
  outcomes: string[]
  hours: number | null
}

export type PlanEntry = {
  week: number
  kind: RowKind | 'empty'
  title: string
  subtopics: string[]
  outcomes: string[]
  minutes: number
  rows: string[]
}

export type SplitPart = { part: string; minutes: number; slides: number }

export type CoursePlan = {
  id: number
  name: string
  term: string
  weeks: number
  minutes_per_class: number
  split: SplitPart[]
  problems: number
}

export type SyllabusDetail = {
  id: number
  version: number
  file_type: 'docx' | 'pdf' | 'manual'
  filename: string
  label: string
  notes: string[]
  rows: SyllabusRow[]
  revision: number
  read_rows: number
  corrections: number
  plan: PlanEntry[]
  flags: string[]
  approval: 'approved' | 'changed since approval' | null
  approved_at: string | null
  applied: Partial<Record<'created' | 'updated' | 'outline_added' | 'kept_spec' | 'kept_edited' | 'not_in_plan', number[]>>
  created_at: string
}

export type SyllabusPage = {
  course: CoursePlan
  current: SyllabusDetail | null
  versions: { id: number; version: number; file_type: string; created_at: string; approved_at: string | null }[]
}

export type Outline = {
  outcomes: string[]
  subtopics: string[]
  sections: SplitPart[]
  problems: number
  source?: string
  edited?: boolean
}

export type OutlineRow = {
  id: number
  week: number
  title: string
  has_spec: boolean
  outline: Outline | null
  revision: number
  state: OutlineState
  approved_at: string | null
}

export type ExamRow ={ id: number; name: string; kind: string; title: string; latest_version: number | null }

export type CourseDetail = Course & { lessons: LessonRow[]; exams: ExamRow[] }

export type Output = {
  id: number
  kind: string
  version: number
  filename: string
  state: 'unchanged' | 'edited' | 'missing'
  spec_version: number
  slide_count: number
  checks: string[]
  created_at: string
  approved_at: string | null
  approval: 'as approved' | 'changed since approval' | null
}

export type Job = {
  id: number
  kind: string
  status: 'queued' | 'running' | 'done' | 'failed'
  result: { skipped?: boolean; version?: number; message?: string; checks?: string[] }
  error: string
  created_at: string
  finished_at: string | null
}

export type Item = { text?: string; eq?: string; level?: number; claim?: string; answer?: boolean }

export type Slide = {
  id: string
  section: string
  layout: string
  title: string
  subtitle?: string | null
  body?: Item[]
  notes: string
  minutes: number
  problem?: string | null
  stage_notes?: string[]
  [key: string]: unknown
}

export type Spec = { spec_version: number; slides: Slide[]; [key: string]: unknown }

export type LessonDetail = LessonRow & {
  course: { id: number; name: string; term: string }
  spec: Spec | null
  spec_versions: { version: number; note: string; created_at: string }[]
  outputs: Output[]
  jobs: Job[]
}

export type TemplateStatus = 'unapproved' | 'approved' | 'changed since sign-off'

export type TemplateRow = {
  id: string
  title: string
  topic: string
  difficulty: string
  status: TemplateStatus
  approved_at: string | null
  hand_ok: boolean
}

export type SampleStage = {
  question: string
  target: string
  work: string[]
  answer: string
  choices: { text: string; correct: boolean; why: string }[]
}

export type TemplateDetail = TemplateRow & {
  params: { name: string; label: string; unit: string; lo: number; hi: number; step: number }[]
  hand: {
    params: Record<string, number>
    results: { key: string; expected: number; engine: number; ok: boolean }[]
    units: Record<string, string>
  }
  limits: { description: string; ok: boolean }[]
  self_test: string[]
  seed: number
  sample: { text: string; params: Record<string, number>; stages: SampleStage[]; check: string[] }
}

export type TosRow = {
  topic: string
  template: string
  difficulty: string
  items: number
  points_each: number
  points: number
  percent: number
  numbers: Record<string, number[]>
  status: TemplateStatus
}

export type ExamDetail = ExamRow & {
  fmt: 'mc' | 'solve'
  folder: string
  items: { template: string; count: number; points: number }[]
  course: { id: number; name: string; term: string }
  tos: TosRow[]
  total_points: number
  sets: Record<string, { number: number; template: string; params: Record<string, number> }[]>
  outputs: Output[]
  jobs: Job[]
}

export class ApiError extends Error {
  status: number
  errors: string[]
  constructor(status: number, message: string, errors: string[] = []) {
    super(message)
    this.status = status
    this.errors = errors
  }
}

function csrfToken(): string {
  const match = document.cookie.match(/(?:^|; )csrftoken=([^;]+)/)
  return match ? decodeURIComponent(match[1]) : ''
}

function flatten(detail: unknown): string[] {
  if (detail == null) return []
  if (typeof detail === 'string') return [detail]
  if (Array.isArray(detail)) return detail.flatMap(flatten)
  if (typeof detail === 'object') {
    return Object.entries(detail as Record<string, unknown>).flatMap(([field, value]) =>
      flatten(value).map((m) => (field === 'detail' || field === 'non_field_errors' ? m : `${field}: ${m}`)),
    )
  }
  return [String(detail)]
}

export async function api<T>(path: string, options: { method?: string; json?: unknown; form?: FormData } = {}): Promise<T> {
  const method = options.method ?? (options.json !== undefined || options.form ? 'POST' : 'GET')
  const headers: Record<string, string> = { Accept: 'application/json' }
  let body: BodyInit | undefined
  if (method !== 'GET') headers['X-CSRFToken'] = csrfToken()
  if (options.json !== undefined) {
    headers['Content-Type'] = 'application/json'
    body = JSON.stringify(options.json)
  } else if (options.form) {
    body = options.form
  }
  let response: Response
  try {
    response = await fetch(`/api/${path}`, { method, headers, body, credentials: 'same-origin' })
  } catch {
    throw new ApiError(0, 'The app server is not answering. Is it running?')
  }
  const data = await response.json().catch(() => null)
  if (!response.ok) {
    const errors: string[] = data && Array.isArray(data.errors) ? data.errors : []
    const message = data && typeof data.detail === 'string' ? data.detail : flatten(data).join(' ') || `Error ${response.status}`
    throw new ApiError(response.status, message, errors)
  }
  return data as T
}
