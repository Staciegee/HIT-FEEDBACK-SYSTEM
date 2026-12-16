import { Link } from 'react-router-dom'
import { useAuth } from './AuthContext'

export default function StaffHome() {
  const { user, logout } = useAuth()

  return (
    <main style={{ maxWidth: 600, margin: '3rem auto', padding: '0 1rem' }}>
      <h1>Welcome, {user.username}</h1>
      <p>Role: {user.role}{user.department ? ` · ${user.department}` : ''}</p>
      <ul>
        {user.role === 'DEPARTMENT' && <li><Link to="/staff/inbox">Department inbox</Link></li>}
        {(user.role === 'MANAGEMENT' || user.role === 'ADMIN') && (
          <li><Link to="/staff/dashboard">Management dashboard</Link></li>
        )}
        {user.role === 'ADMIN' && <li><Link to="/staff/admin">Admin pages</Link></li>}
      </ul>
      <button onClick={logout}>Log out</button>
    </main>
  )
}

export function Placeholder({ title }) {
  return (
    <main style={{ maxWidth: 600, margin: '3rem auto', padding: '0 1rem' }}>
      <h1>{title}</h1>
      <p>Coming soon.</p>
      <Link to="/staff">Back</Link>
    </main>
  )
}