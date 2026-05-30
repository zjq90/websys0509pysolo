import request from './index'

export const getAcademicSeminars = (params) => request.get('/academic-seminars', { params })
export const getAcademicSeminar = (id) => request.get(`/academic-seminars/${id}`)
export const createAcademicSeminar = (data, userId) => request.post('/academic-seminars', data, { params: { user_id: userId } })
export const updateAcademicSeminar = (id, data) => request.put(`/academic-seminars/${id}`, data)
export const reviewAcademicSeminar = (id, data, reviewer) => request.put(`/academic-seminars/${id}/review`, data, { params: { reviewer } })
export const deleteAcademicSeminar = (id) => request.delete(`/academic-seminars/${id}`)
export const getSeminarSummary = (userId) => request.get('/academic-seminars/summary', { params: { user_id: userId } })
