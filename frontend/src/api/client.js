import axios from 'axios'
import { API_BASE_URL } from '../config/constants'

const client = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30_000,
  headers: { 'Content-Type': 'application/json' },
})

client.interceptors.response.use(
  res => res,
  err => {
    const message = err.response?.data?.error || err.message || 'Request failed'
    console.error('[API Error]', message)
    return Promise.reject(new Error(message))
  }
)

export default client
