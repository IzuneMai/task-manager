import type { Task } from '../types/task'

const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export async function getTasks(): Promise<Task[]> {
  const response = await fetch(`${API_URL}/tasks`)
  if (!response.ok) throw await getErrorMessage(response, 'Could not load tasks')
  return response.json() as Promise<Task[]>
}

export async function createTask(title: string, priority: Task['priority']): Promise<Task> {
  const response = await fetch(`${API_URL}/tasks`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title, priority }),
  })

  if (!response.ok) throw await getErrorMessage(response, 'Could not create task')
  return response.json() as Promise<Task>
}

export async function updateTask(taskId: number, title: string, priority: Task['priority']): Promise<Task> {
  const response = await fetch(`${API_URL}/tasks/${taskId}`, {
    method: 'PUT',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title, priority }),
  })

  if (!response.ok) throw await getErrorMessage(response, 'Could not update task')
  return response.json() as Promise<Task>
}

export async function deleteTask(taskId: number): Promise<void> {
  const response = await fetch(`${API_URL}/tasks/${taskId}`, { method: 'DELETE' })
  if (!response.ok) throw await getErrorMessage(response, 'Could not delete task')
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
