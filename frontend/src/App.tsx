import { useEffect, useLayoutEffect, useRef, useState, type FormEvent } from 'react'
import { createTask, deleteTask, getTasks, updateTask, updateTaskStatus } from './services/tasks'
import type { Task } from './types/task'
import MembersPage from './MembersPage'
import AuthPage from './AuthPage'

const Icon = ({ name }: { name: string }) => {
  const common = { width: 18, height: 18, viewBox: '0 0 24 24', fill: 'none', stroke: 'currentColor', strokeWidth: 1.8, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const }
  if (name === 'tasks') return <svg {...common}><rect x="4" y="4" width="16" height="16" rx="3"/><path d="m8 12 2.5 2.5L16 9"/></svg>
  if (name === 'members') return <svg {...common}><circle cx="9" cy="8" r="3"/><path d="M3 20v-1a6 6 0 0 1 12 0v1M16 5.2a3 3 0 0 1 0 5.6M18 14a5 5 0 0 1 3 5v1"/></svg>
  return <svg {...common}><circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/></svg>
}

function TaskManagerApp({ onLogout, email }: { onLogout: () => void; email: string }) {
  const [isAccountMenuOpen, setIsAccountMenuOpen] = useState(false)
  const accountMenuRef = useRef<HTMLDivElement>(null)
  const [activePage, setActivePage] = useState<'tasks' | 'members'>(() => window.location.hash === '#members' ? 'members' : 'tasks')
  const [tasks, setTasks] = useState<Task[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [page, setPage] = useState(1)
  const [isCreateOpen, setIsCreateOpen] = useState(false)
  const [editingTask, setEditingTask] = useState<Task | null>(null)
  const [deletingTask, setDeletingTask] = useState<Task | null>(null)
  const [deleteError, setDeleteError] = useState('')
  const [isDeleting, setIsDeleting] = useState(false)
  const [theme, setTheme] = useState<'light' | 'dark'>(() => localStorage.getItem('pebble-theme') === 'dark' ? 'dark' : 'light')
  const [openMenuId, setOpenMenuId] = useState<number | null>(null)
  const [taskTitle, setTaskTitle] = useState('')
  const [priority, setPriority] = useState<Task['priority']>('Medium')
  const [createError, setCreateError] = useState('')
  const [isCreating, setIsCreating] = useState(false)
  const [searchValue, setSearchValue] = useState('')
  const [debouncedSearch, setDebouncedSearch] = useState('')
  const [selectedPriority, setSelectedPriority] = useState('All')
  const [selectedStatus, setSelectedStatus] = useState('All')
  const [sortOrder, setSortOrder] = useState<'asc' | 'desc'>('asc')
  const [updatingStatusTaskId, setUpdatingStatusTaskId] = useState<number | null>(null)
  const [statusUpdateError, setStatusUpdateError] = useState('')
  const pageSize = 8

  useEffect(() => {
    const syncPage = () => setActivePage(window.location.hash === '#members' ? 'members' : 'tasks')
    window.addEventListener('hashchange', syncPage)
    return () => window.removeEventListener('hashchange', syncPage)
  }, [])

  useEffect(() => {
    function closeOnOutsideClick(event: PointerEvent) {
      if (accountMenuRef.current && !accountMenuRef.current.contains(event.target as Node)) setIsAccountMenuOpen(false)
    }
    document.addEventListener('pointerdown', closeOnOutsideClick)
    return () => document.removeEventListener('pointerdown', closeOnOutsideClick)
  }, [])

  useEffect(() => {
    const timeoutId = window.setTimeout(() => setDebouncedSearch(searchValue), 300)
    return () => window.clearTimeout(timeoutId)
  }, [searchValue])

  useEffect(() => {
    const controller = new AbortController()
    setLoading(true)
    setError('')
    setPage(1)
    getTasks({ search: debouncedSearch, priority: selectedPriority, status: selectedStatus, sort_order: sortOrder }, controller.signal)
      .then(setTasks)
      .catch((err: unknown) => {
        if (err instanceof DOMException && err.name === 'AbortError') return
        setError(err instanceof Error ? err.message : 'Something went wrong')
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false)
      })
    return () => controller.abort()
  }, [debouncedSearch, selectedPriority, selectedStatus, sortOrder])

  useLayoutEffect(() => {
    document.documentElement.dataset.theme = theme
    localStorage.setItem('pebble-theme', theme)
    return () => {
      delete document.documentElement.dataset.theme
    }
  }, [theme])

  async function reloadTasks() {
    const refreshedTasks = await getTasks({ search: searchValue, priority: selectedPriority, status: selectedStatus, sort_order: sortOrder })
    setTasks(refreshedTasks)
    return refreshedTasks
  }

  async function handleStatusChange(taskId: number, status: 'To Do' | 'In Progress' | 'Completed') {
    setUpdatingStatusTaskId(taskId)
    setStatusUpdateError('')
    try {
      await updateTaskStatus(taskId, status)
      setTasks(current => current.map(task => task.id === taskId ? { ...task, status } : task))
    } catch (err) {
      setStatusUpdateError(err instanceof Error ? err.message : 'Could not update task status')
    } finally {
      setUpdatingStatusTaskId(null)
    }
  }

  async function handleCreateTask(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    setCreateError('')
    setIsCreating(true)
    try {
      if (editingTask) await updateTask(editingTask.id, taskTitle.trim(), priority)
      else await createTask(taskTitle.trim(), priority)
      setIsCreateOpen(false)
      setEditingTask(null)
      setTaskTitle('')
      setPriority('Medium')
      setLoading(true)
      setError('')
      const refreshedTasks = await reloadTasks()
      setPage(Math.max(1, Math.ceil(refreshedTasks.length / pageSize)))
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Something went wrong. Please try again.'
      if (isCreateOpen) setCreateError(message)
      else setError(message)
    } finally {
      setIsCreating(false)
      setLoading(false)
    }
  }

  async function handleDeleteTask() {
    if (!deletingTask) return
    setDeleteError('')
    setIsDeleting(true)
    try {
      await deleteTask(deletingTask.id)
      setDeletingTask(null)
      setLoading(true)
      setError('')
      const refreshedTasks = await reloadTasks()
      setPage(Math.min(page, Math.max(1, Math.ceil(refreshedTasks.length / pageSize))))
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Something went wrong. Please try again.'
      if (deletingTask) setDeleteError(message)
      else setError(message)
    } finally {
      setIsDeleting(false)
      setLoading(false)
    }
  }

  const totalPages = Math.max(1, Math.ceil(tasks.length / pageSize))
  const visible = tasks.slice((page - 1) * pageSize, page * pageSize)

  return <div className="app-shell">
    <aside className="sidebar">
      <a className="brand" href="#tasks" aria-label="Pebble tasks"><span className="brand-mark">p</span><span>Pebble</span></a>
      <div className="nav-label">WORKSPACE</div>
      <nav className="nav-list" aria-label="Main navigation">
        <a href="#tasks" className={`nav-item${activePage === 'tasks' ? ' active' : ''}`}><Icon name="tasks"/>Tasks<span className="nav-count">{tasks.length}</span></a>
        <a href="#members" className={`nav-item${activePage === 'members' ? ' active' : ''}`}><Icon name="members"/>Members</a>
      </nav>
      <div className="sidebar-bottom" ref={accountMenuRef}><div className="avatar" title={email || 'Account'}>{email ? email.slice(0, 1).toUpperCase() : 'A'}</div><div className="profile"><strong title={email || 'Account'}>{email || 'Account'}</strong></div><button className="more" type="button" aria-label="Account options" aria-haspopup="menu" aria-expanded={isAccountMenuOpen} onClick={() => setIsAccountMenuOpen(open => !open)}>···</button>{isAccountMenuOpen && <div className="account-menu" role="menu"><button type="button" role="menuitem" onClick={() => { setIsAccountMenuOpen(false); onLogout() }}>Log out</button></div>}</div>
    </aside>
    <main className="main-content">
      <header className="topbar"><div className="breadcrumbs">Workspace <span>/</span> <b>{activePage === 'tasks' ? 'Tasks' : 'Members'}</b></div><div className="top-actions"><button className="theme-toggle" type="button" aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`} title={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`} onClick={() => setTheme(theme === 'light' ? 'dark' : 'light')}>{theme === 'light' ? '☾' : '☀'}</button><button className="icon-button" aria-label="Notifications"><svg className="bell" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9"/><path d="M10 21h4"/></svg><i/></button></div></header>
      {activePage === 'tasks' ? <section className="page-content">
        <div className="heading-row"><div><div className="eyebrow">YOUR WORKSPACE</div><h1>Tasks <span className="title-count">{tasks.length}</span></h1><p className="subtitle">Manage and track your team's work in one place.</p></div><button className="create-button" onClick={() => { setEditingTask(null); setTaskTitle(''); setPriority('Medium'); setCreateError(''); setIsCreateOpen(true) }}><span>＋</span> Create task</button></div>
        <div className="toolbar"><div className="search-box"><Icon name="search"/><input aria-label="Search tasks by title" placeholder="Search tasks" value={searchValue} onChange={(event) => setSearchValue(event.target.value)}/><kbd>⌘ K</kbd></div><div className="toolbar-right"><span className="updated"><span className="live-dot"/> {loading ? 'Updating…' : `${tasks.length} results`}</span><label className="filter-control"><span>Priority</span><select aria-label="Filter by priority" value={selectedPriority} onChange={(event) => setSelectedPriority(event.target.value)}><option>All</option><option>Low</option><option>Medium</option><option>High</option><option>Critical</option></select></label><label className="filter-control"><span>Status</span><select aria-label="Filter by status" value={selectedStatus} onChange={(event) => setSelectedStatus(event.target.value)}><option>All</option><option>To Do</option><option>In Progress</option><option>Completed</option></select></label><button className="view-button" aria-label="List view">☰</button></div></div>
        {statusUpdateError && <div className="status-update-error" role="alert">{statusUpdateError}</div>}
        <div className="table-wrap"><table><thead><tr><th className="check-col"><input type="checkbox" aria-label="Select all tasks"/></th><th><button className="sort-header" type="button" aria-label={`Sort by task name ${sortOrder === 'asc' ? 'descending' : 'ascending'}`} aria-sort={sortOrder === 'asc' ? 'ascending' : 'descending'} onClick={() => setSortOrder(sortOrder === 'asc' ? 'desc' : 'asc')}>TASK NAME <span aria-hidden="true">{sortOrder === 'asc' ? '↑' : '↓'}</span></button></th><th>ASSIGNEE</th><th>PRIORITY</th><th>DUE DATE</th><th>STATUS</th><th></th></tr></thead><tbody>
          {loading && <tr><td colSpan={7}><div className="state"><span className="spinner"/>Loading your tasks…</div></td></tr>}
          {!loading && error && <tr><td colSpan={7}><div className="state error-state"><span className="state-icon">!</span><div><strong>Couldn't load tasks</strong><span>{error}. Check that the backend is running at 127.0.0.1:8000.</span></div><button onClick={() => {setLoading(true); setError(''); getTasks({ search: debouncedSearch, priority: selectedPriority, status: selectedStatus, sort_order: sortOrder }).then(setTasks).catch((err: unknown) => setError(err instanceof Error ? err.message : 'Something went wrong')).finally(() => setLoading(false))}}>Try again</button></div></td></tr>}
          {!loading && !error && visible.map((task, index) => <tr key={task.id}><td className="check-col"><input type="checkbox" aria-label={`Select ${task.title}`}/></td><td><div className="task-name"><span className={`task-symbol symbol-${index % 4}`}>{['◈','◉','✳','⬡'][index % 4]}</span><span>{task.title}</span></div></td><td>{task.assigned_member_id ? <div className="assignee"><span className="member-avatar">{`M${task.assigned_member_id}`}</span><span>Member {task.assigned_member_id}</span></div> : <span className="unassigned"><span>＋</span> Unassigned</span>}</td><td><span className={`priority priority-${task.priority.toLowerCase()}`}><i/>{task.priority}</span></td><td><span className="no-date">—</span></td><td><label className={`status status-${task.status.toLowerCase().replace(/\s+/g,'-')} status-select-label`}><i/><select aria-label={`Status for ${task.title}`} value={task.status} disabled={updatingStatusTaskId === task.id} onChange={event => handleStatusChange(task.id, event.target.value as 'To Do' | 'In Progress' | 'Completed')}><option>To Do</option><option>In Progress</option><option>Completed</option></select></label></td><td><div className="row-actions"><button className="row-more" aria-label={`Options for ${task.title}`} aria-expanded={openMenuId === task.id} onClick={() => setOpenMenuId(openMenuId === task.id ? null : task.id)}>···</button>{openMenuId === task.id && <div className="task-menu"><button onClick={() => { setEditingTask(task); setTaskTitle(task.title); setPriority(task.priority); setCreateError(''); setIsCreateOpen(true); setOpenMenuId(null) }}>Edit</button><button className="delete-menu-item" onClick={() => { setDeletingTask(task); setDeleteError(''); setOpenMenuId(null) }}>Delete</button></div>}</div></td></tr>)}
          {!loading && !error && tasks.length === 0 && <tr><td colSpan={7}><div className="empty-state"><div className="empty-icon">✓</div><strong>You're all caught up</strong><span>Tasks from your workspace will show up here.</span></div></td></tr>}
        </tbody></table></div>
        <footer className="table-footer"><span>Showing <strong>{tasks.length ? (page - 1) * pageSize + 1 : 0}–{Math.min(page * pageSize, tasks.length)}</strong> of <strong>{tasks.length}</strong> tasks</span><div className="pagination"><button disabled={page <= 1} onClick={() => setPage(page - 1)}>← <span>Previous</span></button><span className="page-number">{page}</span><span className="page-of">of {totalPages}</span><button disabled={page >= totalPages} onClick={() => setPage(page + 1)}><span>Next</span> →</button></div></footer>
        <div className="mobile-cards">{visible.map(task => <article className="mobile-card" key={task.id}><div className="mobile-card-top"><strong>{task.title}</strong><button className="mobile-edit" onClick={() => { setEditingTask(task); setTaskTitle(task.title); setPriority(task.priority); setCreateError(''); setIsCreateOpen(true) }}>Edit</button><button className="mobile-delete" onClick={() => { setDeletingTask(task); setDeleteError('') }}>Delete</button><span className={`status status-${task.status.toLowerCase().replace(/\s+/g,'-')}`}><i/>{task.status}</span></div><div className="mobile-card-meta"><span className={`priority priority-${task.priority.toLowerCase()}`}><i/>{task.priority}</span><span>{task.assigned_member_id ? `Member ${task.assigned_member_id}` : 'Unassigned'}</span><span>—</span></div></article>)}</div>
      </section> : <MembersPage />}
    </main>
    {isCreateOpen && <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget && !isCreating) setIsCreateOpen(false) }}>
      <section className="task-modal" role="dialog" aria-modal="true" aria-labelledby="create-task-title">
        <div className="modal-heading"><div><div className="eyebrow">{editingTask ? `TASK #${editingTask.id}` : 'NEW TASK'}</div><h2 id="create-task-title">{editingTask ? 'Edit task' : 'Create task'}</h2></div><button className="modal-close" type="button" aria-label="Close" disabled={isCreating} onClick={() => { setIsCreateOpen(false); setEditingTask(null) }}>×</button></div>
        <form onSubmit={handleCreateTask}>
          <label className="form-field"><span>Task title</span><input autoFocus required maxLength={100} value={taskTitle} onChange={(event) => setTaskTitle(event.target.value)} placeholder="What needs to be done?" /></label>
          <label className="form-field priority-field"><span>Priority</span><select value={priority} onChange={(event) => setPriority(event.target.value as Task['priority'])}><option>Low</option><option>Medium</option><option>High</option><option>Critical</option></select></label>
          {createError && <div className="form-error" role="alert">{createError}</div>}
          <div className="modal-actions"><button className="cancel-button" type="button" disabled={isCreating} onClick={() => { setIsCreateOpen(false); setEditingTask(null) }}>Cancel</button><button className="create-button" type="submit" disabled={isCreating || !taskTitle.trim()}>{isCreating ? (editingTask ? 'Saving…' : 'Creating…') : (editingTask ? 'Save' : 'Create')}</button></div>
        </form>
      </section>
    </div>}
    {deletingTask && <div className="modal-backdrop" onMouseDown={(event) => { if (event.target === event.currentTarget && !isDeleting) setDeletingTask(null) }}>
      <section className="task-modal confirm-modal" role="alertdialog" aria-modal="true" aria-labelledby="delete-task-title" aria-describedby="delete-task-description">
        <div className="modal-heading"><div><div className="eyebrow">DELETE TASK</div><h2 id="delete-task-title">Delete this task?</h2></div><button className="modal-close" type="button" aria-label="Close" disabled={isDeleting} onClick={() => setDeletingTask(null)}>×</button></div>
        <p id="delete-task-description" className="confirm-copy">Are you sure you want to delete <strong>“{deletingTask.title}”</strong>? This action cannot be undone.</p>
        {deleteError && <div className="form-error" role="alert">{deleteError}</div>}
        <div className="modal-actions"><button className="cancel-button" type="button" disabled={isDeleting} onClick={() => setDeletingTask(null)}>Cancel</button><button className="delete-confirm-button" type="button" disabled={isDeleting} onClick={handleDeleteTask}>{isDeleting ? 'Deleting…' : 'Delete task'}</button></div>
      </section>
    </div>}
  </div>
}

function App() {
  const [token, setToken] = useState(() => sessionStorage.getItem('access_token'))
  const [email, setEmail] = useState(() => sessionStorage.getItem('account_email') ?? '')
  useLayoutEffect(() => {
    const handleLogout = () => { sessionStorage.removeItem('account_email'); setToken(null); setEmail('') }
    window.addEventListener('auth:logout', handleLogout)
    return () => window.removeEventListener('auth:logout', handleLogout)
  }, [])
  function signOut() {
    sessionStorage.removeItem('access_token')
    sessionStorage.removeItem('account_email')
    setToken(null)
    setEmail('')
  }
  function signIn(accessToken: string, accountEmail: string) {
    sessionStorage.setItem('access_token', accessToken)
    sessionStorage.setItem('account_email', accountEmail)
    setToken(accessToken)
    setEmail(accountEmail)
  }
  return token ? <TaskManagerApp email={email} onLogout={signOut} /> : <AuthPage onLogin={signIn} />
}
export default App
