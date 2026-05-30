import request from '../utils/request'

export const getApplications = (params) => request.get('/applications/', { params })
export const createApplication = (data, userId) => request.post('/applications/', data, { params: { user_id: userId } })
export const getApplication = (id) => request.get(`/applications/${id}`)
export const updateApplication = (id, data) => request.put(`/applications/${id}`, data)
export const deleteApplication = (id) => request.delete(`/applications/${id}`)
export const reviewApplication = (id, data, reviewerId) => request.put(`/applications/${id}/review`, data, { params: { reviewer_id: reviewerId } })
export const batchReview = (data, reviewerId) => request.post('/applications/batch-review', data, { params: { reviewer_id: reviewerId } })
