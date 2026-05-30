import request from './index'

export const getDepartureMaterials = (params) => request.get('/departure-materials', { params })
export const getDepartureMaterial = (id) => request.get(`/departure-materials/${id}`)
export const createDepartureMaterial = (data, userId) => request.post('/departure-materials', data, { params: { user_id: userId } })
export const updateDepartureMaterial = (id, data) => request.put(`/departure-materials/${id}`, data)
export const reviewDepartureMaterial = (id, data, reviewer) => request.put(`/departure-materials/${id}/review`, data, { params: { reviewer } })
export const deleteDepartureMaterial = (id) => request.delete(`/departure-materials/${id}`)
