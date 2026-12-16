import { apiFetch } from './api'

export interface Credentials {
  email: string
  password: string
}

export async function register(credentials: Credentials): Promise<void> {
  const response = await apiFetch('/auth/register', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(credentials),
  })
  if (!response.ok) throw new Error(await errorMessage(response, 'Could not create account'))
}

export async function login(credentials: Credentials): Promise<string> {
  const response = await apiFetch('/auth/login', {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(credentials),
  })
  if (!response.ok) throw new Error(await errorMessage(response, 'Could not sign in'))
  const result: unknown = await response.json()
  if (typeof result !== 'object' || result === null || !('access_token' in result) || typeof result.access_token !== 'string') {
    throw new Error('The server returned an invalid login response')
  }
  return result.access_token
}

async function errorMessage(response: Response, fallback: string): Promise<string> {
  try {
    const body: unknown = await response.json()
    if (typeof body === 'object' && body !== null && 'detail' in body) {
      const { detail } = body
      if (typeof detail === 'string') return detail
      if (Array.isArray(detail)) return detail.map(item => typeof item === 'object' && item !== null && 'msg' in item ? String(item.msg) : String(item)).join(', ')
    }
  } catch { /* use status-specific fallback */ }
  if (response.status === 401) return 'Invalid email or password.'
  if (response.status === 409) return 'An account with this email already exists.'
  return `${fallback} (${response.status})`
}
