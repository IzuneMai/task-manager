import type { Task } from '../types/task'

const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

export interface TaskFilters {
  search?: string
  priority?: string
  status?: string
  sort_order?: 'asc' | 'desc'
}

export async function getTasks(filters: TaskFilters = {}, signal?: AbortSignal): Promise<Task[]> {
  const query = new URLSearchParams()
  if (filters.search?.trim()) query.set('search', filters.search.trim())
  if (filters.priority && filters.priority !== 'All') query.set('priority', filters.priority)
  if (filters.status && filters.status !== 'All') query.set('status', filters.status)
  if (filters.sort_order) query.set('sort_order', filters.sort_order)
  const queryString = query.toString()
  const response = await fetch(`${API_URL}/tasks${queryString ? `?${queryString}` : ''}`, { signal })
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

export async function updateTaskStatus(taskId: number, status: 'To Do' | 'In Progress' | 'Completed'): Promise<void> {
  const response = await fetch(`${API_URL}/tasks/${taskId}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ status }),
  })

  if (!response.ok) throw await getErrorMessage(response, 'Could not update task status')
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
