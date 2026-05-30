import request from '@/utils/request'

export const authApi = {
  login: (data) => request.post('/auth/login', data),
  register: (data) => request.post('/auth/register', data),
  getProfile: () => request.get('/auth/me'),
  updateProfile: (data) => request.put('/auth/me', data)
}

export const userApi = {
  getList: (params) => request.get('/users', { params }),
  getDetail: (id) => request.get(`/users/${id}`),
  create: (data) => request.post('/users', data),
  update: (id, data) => request.put(`/users/${id}`, data),
  delete: (id) => request.delete(`/users/${id}`)
}

export const achievementApi = {
  getTypes: () => request.get('/achievements/types'),
  createType: (data) => request.post('/achievements/types', data),
  getList: (params) => request.get('/achievements', { params }),
  getDetail: (id) => request.get(`/achievements/${id}`),
  create: (data) => request.post('/achievements', data),
  update: (id, data) => request.put(`/achievements/${id}`, data),
  delete: (id) => request.delete(`/achievements/${id}`),
  submit: (id) => request.post(`/achievements/${id}/submit`),
  approve: (id, data) => request.post(`/achievements/${id}/approve`, data)
}

export const workflowApi = {
  getTypes: () => request.get('/workflows/types'),
  createType: (data) => request.post('/workflows/types', data),
  getList: (params) => request.get('/workflows', { params }),
  getDetail: (id) => request.get(`/workflows/${id}`),
  create: (data) => request.post('/workflows', data),
  update: (id, data) => request.put(`/workflows/${id}`, data),
  delete: (id) => request.delete(`/workflows/${id}`),
  getApplications: (params) => request.get('/workflows/applications', { params }),
  getPendingApprovals: () => request.get('/workflows/applications/pending-approval'),
  createApplication: (data) => request.post('/workflows/applications', data),
  getApplicationDetail: (id) => request.get(`/workflows/applications/${id}`),
  approveApplication: (id, data) => request.post(`/workflows/applications/${id}/approve`, data)
}

export const statisticsApi = {
  getOverview: (params) => request.get('/statistics/overview', { params }),
  getByDepartment: () => request.get('/statistics/by-department'),
  getByPerson: (params) => request.get('/statistics/by-person', { params }),
  getPersonDetail: (id) => request.get(`/statistics/person/${id}`),
  getDepartments: () => request.get('/statistics/departments')
}
