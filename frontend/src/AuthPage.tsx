import { useState, type FormEvent } from 'react'
import { login, register } from './services/auth'

interface Props { onLogin: (token: string, email: string) => void }

export default function AuthPage({ onLogin }: Props) {
  const [mode, setMode] = useState<'login' | 'register'>(() => window.location.hash === '#register' ? 'register' : 'login')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [notice, setNotice] = useState('')
  const [busy, setBusy] = useState(false)

  function changeMode(next: 'login' | 'register') {
    setMode(next); setError(''); setNotice('')
    window.location.hash = next === 'register' ? 'register' : 'login'
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault(); setError(''); setNotice(''); setBusy(true)
    try {
      if (mode === 'register') {
        await register({ email: email.trim(), password })
        setNotice('Account created. You can now sign in.')
        setMode('login'); window.location.hash = 'login'
      } else onLogin(await login({ email: email.trim(), password }), email.trim())
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : 'Something went wrong. Please try again.')
    } finally { setBusy(false) }
  }

  return <main className="auth-page"><section className="auth-card">
    <a className="brand auth-brand" href="#login"><span className="brand-mark">p</span><span>Pebble</span></a>
    <div className="eyebrow">YOUR WORKSPACE</div><h1>{mode === 'login' ? 'Welcome back' : 'Create your account'}</h1>
    <p className="subtitle">{mode === 'login' ? 'Sign in to continue to your tasks.' : 'Register to get started with Pebble.'}</p>
    <form onSubmit={submit}>
      <label className="form-field"><span>Email</span><input type="email" autoComplete="email" required value={email} onChange={event => setEmail(event.target.value)} placeholder="you@example.com" /></label>
      <label className="form-field"><span>Password</span><input type="password" autoComplete={mode === 'login' ? 'current-password' : 'new-password'} required value={password} onChange={event => setPassword(event.target.value)} placeholder="Enter your password" /></label>
      {notice && <div className="auth-notice" role="status">{notice}</div>}{error && <div className="form-error" role="alert">{error}</div>}
      <button className="create-button auth-submit" type="submit" disabled={busy}>{busy ? 'Please wait…' : mode === 'login' ? 'Sign in' : 'Create account'}</button>
    </form>
    <p className="auth-switch">{mode === 'login' ? 'New to Pebble?' : 'Already have an account?'} <button type="button" onClick={() => changeMode(mode === 'login' ? 'register' : 'login')}>{mode === 'login' ? 'Create an account' : 'Sign in'}</button></p>
  </section></main>
}
