import request from '../utils/request'

export const login = (data) => request.post('/auth/login', data)
export const register = (data) => request.post('/auth/register', data)
export const getUsers = (params) => request.get('/auth/users', { params })
export const getUser = (id) => request.get(`/auth/users/${id}`)
export const updateUser = (id, data) => request.put(`/auth/users/${id}`, data)
export const deleteUser = (id) => request.delete(`/auth/users/${id}`)
