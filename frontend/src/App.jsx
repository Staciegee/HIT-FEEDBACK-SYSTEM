import { useEffect, useState } from 'react'
import axios from 'axios'

function App() {
  const [message, setMessage] = useState('Checking backend...')

  useEffect(() => {
    axios
      .get('/api/v1/health/')
      .then((res) => setMessage(res.data.message))
      .catch(() => setMessage('Cannot reach the backend'))
  }, [])

  return <h1>{message}</h1>
}

export default App