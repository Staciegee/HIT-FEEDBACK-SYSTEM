import axios from 'axios'

const api = axios.create({ baseURL: '/api/v1' })

export function saveTokens({ access, refresh }) {
  localStorage.setItem('access', access)
  if (refresh) localStorage.setItem('refresh', refresh)
}

export function clearTokens() {
  localStorage.removeItem('access')
  localStorage.removeItem('refresh')
}

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const original = error.config
    const refresh = localStorage.getItem('refresh')
    const isAuthCall = original.url.includes('/auth/')
    if (error.response?.status === 401 && refresh && !original._retry && !isAuthCall) {
      original._retry = true
      try {
        const { data } = await axios.post('/api/v1/auth/refresh/', { refresh })
        saveTokens({ access: data.access })
        original.headers.Authorization = `Bearer ${data.access}`
        return api(original)
      } catch {
        clearTokens()
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

export default api