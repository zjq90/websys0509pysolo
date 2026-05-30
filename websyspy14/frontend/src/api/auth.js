import request from './index'

export const login = (data) => request.post('/auth/login', data)
export const getUsers = (params) => request.get('/auth/users', { params })
export const createUser = (data) => request.post('/auth/users', data)
export const updateUser = (id, data) => request.put(`/auth/users/${id}`, data)
export const deleteUser = (id) => request.delete(`/auth/users/${id}`)
