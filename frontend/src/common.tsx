import { useCallback, useEffect, useState } from 'react'
import { ApiError, api } from './api.ts'

export type Load<T> = { data: T | null; error: ApiError | null; loading: boolean; reload: () => Promise<void> }

/** Fetch an API path, with loading and error states and a reload function. */
export function useLoad<T>(path: string): Load<T> {
  const [data, setData] = useState<T | null>(null)
  const [error, setError] = useState<ApiError | null>(null)
  const [loading, setLoading] = useState(true)
  const reload = useCallback(async () => {
    try {
      setData(await api<T>(path))
      setError(null)
    } catch (e) {
      setError(e instanceof ApiError ? e : new ApiError(0, 'Something went wrong.'))
    } finally {
      setLoading(false)
    }
  }, [path])
  useEffect(() => {
    setLoading(true)
    void reload()
  }, [reload])
  return { data, error, loading, reload }
}

export function Loading({ what }: { what: string }) {
  return (
    <p className="muted" role="status">
      Loading {what}…
    </p>
  )
}

export function ErrorBox({ error, title }: { error: ApiError | null; title?: string }) {
  if (!error) return null
  return (
    <div className="error" role="alert">
      <p>
        <strong>{title ?? 'That did not work.'}</strong> {error.message}
      </p>
      {error.errors.length > 0 && (
        <ul>
          {error.errors.map((m) => (
            <li key={m}>{m}</li>
          ))}
        </ul>
      )}
    </div>
  )
}

export function asError(e: unknown): ApiError {
  return e instanceof ApiError ? e : new ApiError(0, 'Something went wrong.')
}

export function when(iso: string | null): string {
  if (!iso) return ''
  return new Date(iso).toLocaleString(undefined, { dateStyle: 'medium', timeStyle: 'short' })
}
