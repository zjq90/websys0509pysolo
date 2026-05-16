import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

let isRedirecting = false

api.interceptors.request.use(
  config => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  error => Promise.reject(error)
)

api.interceptors.response.use(
  response => response,
  error => {
    if (error.response?.status === 401 && !isRedirecting) {
      isRedirecting = true
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      if (window.location.pathname !== '/login') {
        window.location.href = '/login'
      }
      setTimeout(() => {
        isRedirecting = false
      }, 1000)
    }
    return Promise.reject(error)
  }
)

export const authAPI = {
  login: (data) => api.post('/login', data),
  getUserInfo: () => api.get('/users/me')
}

export const disciplineAPI = {
  getAll: (params) => api.get('/disciplines', { params }),
  getById: (id) => api.get(`/disciplines/${id}`),
  create: (data) => api.post('/disciplines', data),
  update: (id, data) => api.put(`/disciplines/${id}`, data),
  delete: (id) => api.delete(`/disciplines/${id}`)
}

export const thesisAPI = {
  getAll: (params) => api.get('/theses', { params }),
  getById: (id) => api.get(`/theses/${id}`),
  create: (data) => api.post('/theses', data),
  update: (id, data) => api.put(`/theses/${id}`, data),
  delete: (id) => api.delete(`/theses/${id}`),
  getReviews: (id) => api.get(`/theses/${id}/reviews`),
  updateReview: (reviewId, data) => api.put(`/theses/reviews/${reviewId}`, data)
}

export const statisticsAPI = {
  getOverview: () => api.get('/statistics'),
  getStudentStats: () => api.get('/statistics/students'),
  getEnrollmentStats: () => api.get('/statistics/enrollments')
}

export const studentAPI = {
  getAll: (params) => api.get('/students', { params }),
  getById: (id) => api.get(`/students/${id}`),
  create: (data) => api.post('/students', data),
  update: (id, data) => api.put(`/students/${id}`, data),
  delete: (id) => api.delete(`/students/${id}`)
}

export default api
