export interface Task {
  id: number
  title: string
  priority: 'Low' | 'Medium' | 'High' | 'Critical' | string
  status: string
  assigned_member_id: number | null
}
