import { useEffect, useState, type FormEvent } from 'react'
import { createMember, deleteMember, getMembers, updateMember } from './services/members'
import type { Member } from './types/member'

function MembersPage() {
  const [members, setMembers] = useState<Member[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [isFormOpen, setIsFormOpen] = useState(false)
  const [editingMember, setEditingMember] = useState<Member | null>(null)
  const [memberName, setMemberName] = useState('')
  const [formError, setFormError] = useState('')
  const [isSaving, setIsSaving] = useState(false)
  const [deletingMember, setDeletingMember] = useState<Member | null>(null)
  const [deleteError, setDeleteError] = useState('')
  const [isDeleting, setIsDeleting] = useState(false)

  useEffect(() => {
    const controller = new AbortController()
    setLoading(true)
    setError('')
    getMembers(controller.signal)
      .then(setMembers)
      .catch((err: unknown) => {
        if (err instanceof DOMException && err.name === 'AbortError') return
        setError(err instanceof Error ? err.message : 'Something went wrong')
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false)
      })
    return () => controller.abort()
  }, [])

  function openCreateForm() {
    setEditingMember(null)
    setMemberName('')
    setFormError('')
    setIsFormOpen(true)
  }

  function openEditForm(member: Member) {
    setEditingMember(member)
    setMemberName(member.name)
    setFormError('')
    setIsFormOpen(true)
  }

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    const name = memberName.trim()
    if (!name) {
      setFormError('Member name cannot be empty')
      return
    }
    setIsSaving(true)
    setFormError('')
    try {
      const savedMember = editingMember
        ? await updateMember(editingMember.id, name)
        : await createMember(name)
      setMembers(current => editingMember
        ? current.map(member => member.id === savedMember.id ? savedMember : member)
        : [...current, savedMember])
      setIsFormOpen(false)
    } catch (err) {
      setFormError(err instanceof Error ? err.message : 'Could not save member')
    } finally {
      setIsSaving(false)
    }
  }

  async function handleDelete() {
    if (!deletingMember) return
    setIsDeleting(true)
    setDeleteError('')
    try {
      await deleteMember(deletingMember.id)
      setMembers(current => current.filter(member => member.id !== deletingMember.id))
      setDeletingMember(null)
    } catch (err) {
      setDeleteError(err instanceof Error ? err.message : 'Could not delete member')
    } finally {
      setIsDeleting(false)
    }
  }

  return <>
    <section className="page-content">
      <div className="heading-row"><div><div className="eyebrow">YOUR WORKSPACE</div><h1>Members <span className="title-count">{members.length}</span></h1><p className="subtitle">Manage the people in your workspace.</p></div><button className="create-button" aria-label="Add Member" onClick={openCreateForm}><span>＋</span> Add Member</button></div>
      <div className="table-wrap members-table-wrap"><table className="members-table"><thead><tr><th>MEMBER</th><th>ID</th><th aria-label="Actions"></th></tr></thead><tbody>
        {loading && <tr><td colSpan={3}><div className="state"><span className="spinner"/>Loading members…</div></td></tr>}
        {!loading && error && <tr><td colSpan={3}><div className="state error-state"><span className="state-icon">!</span><div><strong>Couldn't load members</strong><span>{error}. Check that the backend is running at 127.0.0.1:8000.</span></div><button onClick={() => { setLoading(true); setError(''); getMembers().then(setMembers).catch((err: unknown) => setError(err instanceof Error ? err.message : 'Something went wrong')).finally(() => setLoading(false)) }}>Try again</button></div></td></tr>}
        {!loading && !error && members.map(member => <tr key={member.id}><td><div className="member-name"><span className="member-avatar">{member.name.trim().slice(0, 1).toUpperCase()}</span><strong>{member.name}</strong></div></td><td className="member-id">#{member.id}</td><td><div className="member-actions"><button type="button" onClick={() => openEditForm(member)}>Edit</button><button type="button" className="member-delete-action" onClick={() => { setDeletingMember(member); setDeleteError('') }}>Delete</button></div></td></tr>)}
        {!loading && !error && members.length === 0 && <tr><td colSpan={3}><div className="empty-state"><div className="empty-icon"><IconPeople /></div><strong>No members yet</strong><span>Add a member to your workspace to get started.</span></div></td></tr>}
      </tbody></table></div>
    </section>
    {isFormOpen && <div className="modal-backdrop" onMouseDown={event => { if (event.target === event.currentTarget && !isSaving) setIsFormOpen(false) }}>
      <section className="task-modal" role="dialog" aria-modal="true" aria-labelledby="member-form-title">
        <div className="modal-heading"><div><div className="eyebrow">{editingMember ? `MEMBER #${editingMember.id}` : 'NEW MEMBER'}</div><h2 id="member-form-title">{editingMember ? 'Edit member' : 'Add member'}</h2></div><button className="modal-close" type="button" aria-label="Close" disabled={isSaving} onClick={() => setIsFormOpen(false)}>×</button></div>
        <form onSubmit={handleSubmit}><label className="form-field"><span>Member name</span><input autoFocus required maxLength={100} value={memberName} onChange={event => setMemberName(event.target.value)} placeholder="Enter a name" /></label>{formError && <div className="form-error" role="alert">{formError}</div>}<div className="modal-actions"><button className="cancel-button" type="button" disabled={isSaving} onClick={() => setIsFormOpen(false)}>Cancel</button><button className="create-button" type="submit" disabled={isSaving || !memberName.trim()}>{isSaving ? 'Saving…' : editingMember ? 'Save' : 'Add member'}</button></div></form>
      </section>
    </div>}
    {deletingMember && <div className="modal-backdrop" onMouseDown={event => { if (event.target === event.currentTarget && !isDeleting) setDeletingMember(null) }}>
      <section className="task-modal confirm-modal" role="alertdialog" aria-modal="true" aria-labelledby="delete-member-title" aria-describedby="delete-member-description">
        <div className="modal-heading"><div><div className="eyebrow">DELETE MEMBER</div><h2 id="delete-member-title">Delete this member?</h2></div><button className="modal-close" type="button" aria-label="Close" disabled={isDeleting} onClick={() => setDeletingMember(null)}>×</button></div>
        <p id="delete-member-description" className="confirm-copy">Are you sure you want to delete <strong>“{deletingMember.name}”</strong>? This action cannot be undone.</p>
        {deleteError && <div className="form-error" role="alert">{deleteError}</div>}
        <div className="modal-actions"><button className="cancel-button" type="button" disabled={isDeleting} onClick={() => setDeletingMember(null)}>Cancel</button><button className="delete-confirm-button" type="button" disabled={isDeleting} onClick={handleDelete}>{isDeleting ? 'Deleting…' : 'Delete member'}</button></div>
      </section>
    </div>}
  </>
}

function IconPeople() {
  return <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3"/><path d="M3 20v-1a6 6 0 0 1 12 0v1M16 5.2a3 3 0 0 1 0 5.6M18 14a5 5 0 0 1 3 5v1"/></svg>
}

export default MembersPage
