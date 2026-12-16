import { Navigate, Route, Routes } from 'react-router-dom'
import Login from './Login'
import ProtectedRoute from './ProtectedRoute'
import StaffHome, { Placeholder } from './StaffHome'

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/staff" element={<ProtectedRoute><StaffHome /></ProtectedRoute>} />
      <Route path="/staff/inbox" element={
        <ProtectedRoute roles={['DEPARTMENT']}><Placeholder title="Department inbox" /></ProtectedRoute>
      } />
      <Route path="/staff/dashboard" element={
        <ProtectedRoute roles={['MANAGEMENT', 'ADMIN']}><Placeholder title="Management dashboard" /></ProtectedRoute>
      } />
      <Route path="/staff/admin" element={
        <ProtectedRoute roles={['ADMIN']}><Placeholder title="Admin pages" /></ProtectedRoute>
      } />
      <Route path="*" element={<Navigate to="/login" replace />} />
    </Routes>
  )
}