import axios from 'axios'
import { useAuthStore } from '@/stores/auth'
import { ElMessage } from 'element-plus'
import router from '@/router'

const api = axios.create({
  baseURL: '/api',
  timeout: 30000,
  maxRedirects: 0
})

api.interceptors.request.use(
  (config) => {
    const authStore = useAuthStore()
    if (authStore.token) {
      config.headers.Authorization = `Bearer ${authStore.token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

api.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    if (error.response) {
      const status = error.response.status
      
      if (status === 307 || status === 301 || status === 302) {
        const newUrl = error.response.headers.location
        if (newUrl) {
          const authStore = useAuthStore()
          const config = { ...error.config }
          config.url = newUrl.replace('http://localhost:8000', '')
          if (authStore.token) {
            config.headers.Authorization = `Bearer ${authStore.token}`
          }
          return api.request(config)
        }
      }
      
      if (status === 401) {
        const authStore = useAuthStore()
        if (authStore.token) {
          authStore.logout()
          ElMessage.error('登录已过期，请重新登录')
          router.push('/login')
        }
      } else if (status === 403) {
        ElMessage.error('权限不足')
      } else if (status === 404) {
        ElMessage.error('资源不存在')
      } else if (status >= 500) {
        ElMessage.error('服务器错误')
      } else {
        const message = error.response.data?.detail || error.response.data?.message || '请求失败'
        ElMessage.error(message)
      }
    } else if (error.request) {
      ElMessage.error('网络错误，请检查网络连接')
    } else {
      ElMessage.error('请求配置错误')
    }
    
    return Promise.reject(error)
  }
)

export default api
