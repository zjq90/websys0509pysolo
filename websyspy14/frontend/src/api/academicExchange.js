import request from './index'

export const getAcademicExchanges = (params) => request.get('/academic-exchanges', { params })
export const getAcademicExchange = (id) => request.get(`/academic-exchanges/${id}`)
export const createAcademicExchange = (data, userId) => request.post('/academic-exchanges', data, { params: { user_id: userId } })
export const updateAcademicExchange = (id, data) => request.put(`/academic-exchanges/${id}`, data)
export const reviewAcademicExchange = (id, data, reviewer) => request.put(`/academic-exchanges/${id}/review`, data, { params: { reviewer } })
export const deleteAcademicExchange = (id) => request.delete(`/academic-exchanges/${id}`)
export const getExchangeStatistics = () => request.get('/academic-exchanges/statistics')
