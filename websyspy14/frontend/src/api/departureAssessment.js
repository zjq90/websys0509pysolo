import request from './index'

export const getDepartureAssessments = (params) => request.get('/departure-assessments', { params })
export const getDepartureAssessment = (id) => request.get(`/departure-assessments/${id}`)
export const createDepartureAssessment = (data) => request.post('/departure-assessments', data)
export const updateDepartureAssessment = (id, data) => request.put(`/departure-assessments/${id}`, data)
export const deleteDepartureAssessment = (id) => request.delete(`/departure-assessments/${id}`)
