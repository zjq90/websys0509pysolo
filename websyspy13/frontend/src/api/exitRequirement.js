import request from '../utils/request'

export const getExitRequirements = (params) => request.get('/exit-requirements/', { params })
export const createExitRequirement = (data) => request.post('/exit-requirements/', data)
export const updateExitRequirement = (id, data) => request.put(`/exit-requirements/${id}`, data)
export const deleteExitRequirement = (id) => request.delete(`/exit-requirements/${id}`)

export const getExitRecords = (userId) => request.get(`/exit-requirements/records/${userId}`)
export const createExitRecord = (data, userId) => request.post('/exit-requirements/records', data, { params: { user_id: userId } })
export const updateExitRecord = (id, data) => request.put(`/exit-requirements/records/${id}`, data)
export const deleteExitRecord = (id) => request.delete(`/exit-requirements/records/${id}`)
export const checkExitQualification = (userId) => request.get(`/exit-requirements/check/${userId}`)
