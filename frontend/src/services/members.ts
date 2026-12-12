import type { Member } from '../types/member'

const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export async function getMembers(signal?: AbortSignal): Promise<Member[]> {
  const response = await fetch(`${API_URL}/members`, { signal })
  if (!response.ok) throw await getErrorMessage(response, 'Could not load members')
  return response.json() as Promise<Member[]>
}

export async function createMember(name: string): Promise<Member> {
  const response = await fetch(`${API_URL}/members`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name }),
  })
  if (!response.ok) throw await getErrorMessage(response, 'Could not create member')
  return response.json() as Promise<Member>
}

export async function updateMember(memberId: number, name: string): Promise<Member> {
  const response = await fetch(`${API_URL}/members/${memberId}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ name }),
  })
  if (!response.ok) throw await getErrorMessage(response, 'Could not update member')
  return response.json() as Promise<Member>
}

export async function deleteMember(memberId: number): Promise<void> {
  const response = await fetch(`${API_URL}/members/${memberId}`, { method: 'DELETE' })
  if (!response.ok) throw await getErrorMessage(response, 'Could not delete member')
}

async function getErrorMessage(response: Response, fallback: string): Promise<Error> {
  try {
    const body: unknown = await response.json()
    if (typeof body === 'object' && body !== null && 'detail' in body) {
      const { detail } = body
      if (typeof detail === 'string') return new Error(detail)
      if (Array.isArray(detail)) {
        return new Error(detail.map((item) => typeof item === 'object' && item !== null && 'msg' in item ? String(item.msg) : String(item)).join(', '))
      }
    }
  } catch {
    // Use the status based message when the response has no JSON error body.
  }
  return new Error(`${fallback} (${response.status})`)
}
