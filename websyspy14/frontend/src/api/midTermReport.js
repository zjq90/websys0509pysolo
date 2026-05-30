import request from './index'

export const getMidTermReports = (params) => request.get('/mid-term-reports', { params })
export const getMidTermReport = (id) => request.get(`/mid-term-reports/${id}`)
export const createMidTermReport = (data, userId) => request.post('/mid-term-reports', data, { params: { user_id: userId } })
export const updateMidTermReport = (id, data) => request.put(`/mid-term-reports/${id}`, data)
export const reviewMidTermReport = (id, data, reviewer) => request.put(`/mid-term-reports/${id}/review`, data, { params: { reviewer } })
export const deleteMidTermReport = (id) => request.delete(`/mid-term-reports/${id}`)
