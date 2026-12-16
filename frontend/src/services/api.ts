const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export function getApiUrl(path: string): string {
  return `${API_URL}${path}`
}

export async function apiFetch(path: string, init: RequestInit = {}): Promise<Response> {
  const headers = new Headers(init.headers)
  const token = sessionStorage.getItem('access_token')
  if (token) headers.set('Authorization', `Bearer ${token}`)
  const response = await fetch(getApiUrl(path), { ...init, headers })
  if (response.status === 401 && token) {
    sessionStorage.removeItem('access_token')
    sessionStorage.removeItem('account_email')
    window.dispatchEvent(new Event('auth:logout'))
  }
  return response
}
