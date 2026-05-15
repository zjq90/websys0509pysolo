import request, { get, post, put, del, uploadFile } from './request'

export const authApi = {
  login: (data) => request({ url: '/auth/login', method: 'POST', data, formData: true }),
  register: (data) => post('/auth/register', data),
  getUserInfo: () => get('/auth/me')
}

export const studentApi = {
  getList: (params) => get('/students', params),
  getDetail: (id) => get(`/students/${id}`),
  update: (id, data) => put(`/students/${id}`, data),
  delete: (id) => del(`/students/${id}`),
  getProfile: () => get('/students/profile')
}

export const thesisApi = {
  getList: (params) => get('/theses', params),
  getDetail: (id) => get(`/theses/${id}`),
  create: (data) => post('/theses', data),
  update: (id, data) => put(`/theses/${id}`, data),
  delete: (id) => del(`/theses/${id}`),
  submit: (id) => post(`/theses/${id}/submit`),
  upload: (filePath) => uploadFile('/theses/upload', filePath),
  review: (id, data) => post(`/theses/${id}/review`, data)
}

export const plagiarismApi = {
  getList: (params) => get('/plagiarism-checks', params),
  getDetail: (id) => get(`/plagiarism-checks/${id}`),
  create: (data) => post('/plagiarism-checks', data),
  submit: (id) => post(`/plagiarism-checks/${id}/submit`),
  uploadResult: (id, filePath) => uploadFile(`/plagiarism-checks/${id}/upload-result`, filePath)
}

export const degreeApi = {
  getList: (params) => get('/degree-applications', params),
  getDetail: (id) => get(`/degree-applications/${id}`),
  create: (data) => post('/degree-applications', data),
  submit: (id) => post(`/degree-applications/${id}/submit`),
  review: (id, data) => post(`/degree-applications/${id}/review`, data),
  getConditions: () => get('/degree-conditions')
}

export const achievementApi = {
  getList: (params) => get('/research-achievements', params),
  getDetail: (id) => get(`/research-achievements/${id}`),
  create: (data) => post('/research-achievements', data),
  update: (id, data) => put(`/research-achievements/${id}`, data),
  delete: (id) => del(`/research-achievements/${id}`)
}

export const collegeApi = {
  getList: (params) => get('/colleges', params),
  getMajors: (collegeId) => get(`/colleges/${collegeId}/majors`)
}

export const dashboardApi = {
  getStats: () => get('/dashboard/stats'),
  getStudentStats: () => get('/dashboard/student-stats')
}

export const certificateApi = {
  getList: (params) => get('/certificates', params),
  generate: (data) => post('/certificates/generate', data),
  download: (id) => get(`/certificates/${id}/download`)
}
