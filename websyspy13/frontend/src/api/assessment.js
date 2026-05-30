import request from '../utils/request'

export const getAssessmentSettings = (params) => request.get('/assessments/settings', { params })
export const createAssessmentSetting = (data) => request.post('/assessments/settings', data)
export const updateAssessmentSetting = (id, data) => request.put(`/assessments/settings/${id}`, data)
export const deleteAssessmentSetting = (id) => request.delete(`/assessments/settings/${id}`)

export const getAssessmentRecords = (params) => request.get('/assessments/records', { params })
export const createAssessmentRecord = (data, userId) => request.post('/assessments/records', data, { params: { user_id: userId } })
export const getAssessmentRecord = (id) => request.get(`/assessments/records/${id}`)
export const updateAssessmentRecord = (id, data) => request.put(`/assessments/records/${id}`, data)
export const reviewAssessmentRecord = (id, params) => request.put(`/assessments/records/${id}/review`, null, { params })
export const deleteAssessmentRecord = (id) => request.delete(`/assessments/records/${id}`)
