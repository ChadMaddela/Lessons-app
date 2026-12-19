// Calls to the Django API. Every change sends Django's CSRF token from its cookie.

export type Course = {
  id: number
  name: string
  code: string
  term: string
  minutes_per_class: number
  folder: string
  lesson_count: number
}

export type LessonRow = {
  id: number
  week: number
  title: string
  label: 'open' | 'private' | 'no_ai'
  spec_version: number
  folder: string
  latest_slides: { version: number; approved: boolean } | null
}

export type CourseDetail = Course & { lessons: LessonRow[] }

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
