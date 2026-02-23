import axios from 'axios'
import store from '../store'
import router from '../router'

const api = axios.create({
  baseURL: process.env.VUE_APP_API_URL || 'http://localhost:5000/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

// Request interceptor
api.interceptors.request.use(
  config => {
    const token = store.getters['auth/getToken']
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  response => response,
  error => {
    if (error.response && error.response.status === 401) {
      // Token expired or invalid
      store.dispatch('auth/logout')
      router.push('/login')
      // Optional: Show toast notification
      alert('Session expired. Please login again.')
    }
    return Promise.reject(error)
  }
)

export default api