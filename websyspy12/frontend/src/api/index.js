import axios from 'axios'

const request = axios.create({
  baseURL: '/api',
  timeout: 10000
})

request.interceptors.request.use(
  config => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers['Authorization'] = `Bearer ${token}`
    }
    return config
  },
  error => {
    return Promise.reject(error)
  }
)

request.interceptors.response.use(
  response => response.data,
  error => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const authAPI = {
  login: (data) => request.post('/auth/login', new URLSearchParams(data)),
  getCurrentUser: () => request.get('/auth/me'),
  changePassword: (data) => request.put('/auth/change-password', null, { params: data })
}

export const adminAPI = {
  getUsers: (params) => request.get('/admin/users', { params }),
  createUser: (data) => request.post('/admin/users', data),
  updateUser: (id, data) => request.put(`/admin/users/${id}`, data),
  deleteUser: (id) => request.delete(`/admin/users/${id}`),
  
  getRecruitmentSettings: (params) => request.get('/admin/recruitment-settings', { params }),
  createRecruitmentSetting: (data) => request.post('/admin/recruitment-settings', data),
  updateRecruitmentSetting: (id, data) => request.put(`/admin/recruitment-settings/${id}`, data),
  deleteRecruitmentSetting: (id) => request.delete(`/admin/recruitment-settings/${id}`),
  
  getAdvisorQualifications: (params) => request.get('/admin/advisor-qualifications', { params }),
  approveAdvisorQualification: (id, data) => request.put(`/admin/advisor-qualifications/${id}/approve`, data),
  batchApproveQualifications: (data) => request.post('/admin/advisor-qualifications/batch-approve', data),
  batchDeleteQualifications: (data) => request.post('/admin/advisor-qualifications/batch-delete', data),
  
  getRecruitmentApplications: (params) => request.get('/admin/recruitment-applications', { params }),
  approveRecruitmentApplication: (id) => request.put(`/admin/recruitment-applications/${id}/approve`, {}),
  returnRecruitmentApplication: (id, data) => request.put(`/admin/recruitment-applications/${id}/return`, data),
  rejectRecruitmentApplication: (id, data) => request.put(`/admin/recruitment-applications/${id}/reject`, data),
  batchApproveRecruitmentApplications: (data) => request.post('/admin/recruitment-applications/batch-approve', data),
  batchDeleteRecruitmentApplications: (data) => request.post('/admin/recruitment-applications/batch-delete', data),
  
  getRecruitmentPlans: (params) => request.get('/admin/recruitment-plans', { params }),
  createRecruitmentPlan: (data) => request.post('/admin/recruitment-plans', data),
  updateRecruitmentPlan: (id, data) => request.put(`/admin/recruitment-plans/${id}`, data),
  copyRecruitmentPlan: (id) => request.post(`/admin/recruitment-plans/${id}/copy`),
  deleteRecruitmentPlan: (id) => request.delete(`/admin/recruitment-plans/${id}`),
  
  getAdvisorLibrary: (params) => request.get('/admin/advisor-library', { params }),
  updateAdvisorRecruitmentStatus: (id, data) => request.put(`/admin/advisor-library/${id}/status`, data),
  removeFromAdvisorLibrary: (id) => request.delete(`/admin/advisor-library/${id}`),
  
  getApprovalProcesses: () => request.get('/admin/approval-processes'),
  createApprovalProcess: (data) => request.post('/admin/approval-processes', data),
  updateApprovalProcess: (id, data) => request.put(`/admin/approval-processes/${id}`, data),
  deleteApprovalProcess: (id) => request.delete(`/admin/approval-processes/${id}`),
  
  getApplications: (params) => request.get('/admin/applications', { params }),
  updateApplicationStatus: (id, data) => request.put(`/admin/applications/${id}/status`, data),
  approveApplication: (id, data) => request.post(`/admin/applications/${id}/approval`, data),
  batchApproveApplications: (data, params) => request.post('/admin/applications/batch-approve', data, { params }),
  
  getDepartments: () => request.get('/admin/departments'),
  createDepartment: (data) => request.post('/admin/departments', data),
  
  getDisciplines: () => request.get('/admin/disciplines'),
  createDiscipline: (data) => request.post('/admin/disciplines', data),
  
  getMobileStations: () => request.get('/admin/mobile-stations'),
  createMobileStation: (data) => request.post('/admin/mobile-stations', data)
}

export const advisorAPI = {
  getProfile: () => request.get('/advisor/profile'),
  updateProfile: (data) => request.put('/advisor/profile', data),
  
  getQualifications: (params) => request.get('/advisor/advisor-qualifications', { params }),
  createQualification: (data) => request.post('/advisor/advisor-qualifications', data),
  updateQualification: (id, data) => request.put(`/advisor/advisor-qualifications/${id}`, data),
  deleteQualification: (id) => request.delete(`/advisor/advisor-qualifications/${id}`),
  
  getRecruitmentApplications: (params) => request.get('/advisor/recruitment-applications', { params }),
  getRecruitments: (params) => request.get('/advisor/recruitment-applications', { params }),
  createRecruitmentApplication: (data) => request.post('/advisor/recruitment-applications', data),
  createRecruitment: (data) => request.post('/advisor/recruitment-applications', data),
  updateRecruitmentApplication: (id, data) => request.put(`/advisor/recruitment-applications/${id}`, data),
  updateRecruitment: (id, data) => request.put(`/advisor/recruitment-applications/${id}`, data),
  deleteRecruitmentApplication: (id) => request.delete(`/advisor/recruitment-applications/${id}`),
  
  getMyApplicants: (params) => request.get('/advisor/my-applicants', { params }),
  getApplicants: (params) => request.get('/advisor/my-applicants', { params }),
  approveInterview: (id) => request.put(`/advisor/my-applicants/${id}/approve`),
  
  getActiveSetting: () => request.get('/advisor/recruitment-settings/active')
}

export const studentAPI = {
  getProfile: () => request.get('/student/profile'),
  updateProfile: (data) => request.put('/student/profile', data),
  
  getApplications: (params) => request.get('/student/applications', { params }),
  getApplicationDetail: (id) => request.get(`/student/applications/${id}`),
  createApplication: (data) => request.post('/student/applications', data),
  updateApplication: (id, data) => request.put(`/student/applications/${id}`, data),
  
  getAttachments: (appId) => request.get(`/student/applications/${appId}/attachments`),
  uploadAttachment: (appId, category, file) => {
    const formData = new FormData()
    formData.append('file', file)
    return request.post(`/student/applications/${appId}/attachments`, formData, {
      params: { category },
      headers: { 'Content-Type': 'multipart/form-data' }
    })
  },
  deleteAttachment: (appId, attachmentId) => request.delete(`/student/applications/${appId}/attachments/${attachmentId}`)
}

export const commonAPI = {
  getNotifications: (params) => request.get('/common/notifications', { params }),
  getUnreadCount: () => request.get('/common/notifications/unread-count'),
  markNotificationRead: (id) => request.put(`/common/notifications/${id}/read`),
  markAllRead: () => request.put('/common/notifications/read-all'),
  sendNotification: (data) => request.post('/common/notifications/send', data),
  
  getDepartments: () => request.get('/common/departments'),
  getDisciplines: () => request.get('/common/disciplines'),
  getMobileStations: (params) => request.get('/common/mobile-stations', { params }),
  
  getPortalPlans: (params) => request.get('/common/portal/plans', { params }),
  getPortalPlanDetail: (id) => request.get(`/common/portal/plans/${id}`),
  getPortalYears: () => request.get('/common/portal/years')
}

export const authApi = authAPI
export const adminApi = adminAPI
export const advisorApi = advisorAPI
export const studentApi = studentAPI
export const commonApi = commonAPI
export const recruitmentApi = {
  getPublishedPlans: (params) => request.get('/common/portal/plans', { params }),
  getPortalFilters: () => request.get('/common/portal/filters'),
  getPlanDetail: (id) => request.get(`/common/portal/plans/${id}`)
}

export default request
