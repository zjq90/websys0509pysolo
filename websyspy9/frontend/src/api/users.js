import request from '@/utils/request'

export function getUsers(params) {
  return request({
    url: '/users',
    method: 'get',
    params
  })
}

export function getUser(id) {
  return request({
    url: `/users/${id}`,
    method: 'get'
  })
}

export function createUser(data) {
  return request({
    url: '/users',
    method: 'post',
    data
  })
}

export function updateUser(id, data) {
  return request({
    url: `/users/${id}`,
    method: 'put',
    data
  })
}

export function deleteUser(id) {
  return request({
    url: `/users/${id}`,
    method: 'delete'
  })
}

export function updateLoginStatus(id, allowLogin) {
  return request({
    url: `/users/${id}/login-status`,
    method: 'patch',
    params: { allow_login: allowLogin }
  })
}

export function updateModifyStatus(id, allowModify) {
  return request({
    url: `/users/${id}/modify-status`,
    method: 'patch',
    params: { allow_modify: allowModify }
  })
}

export function getUserPassword(id) {
  return request({
    url: `/users/${id}/password`,
    method: 'get'
  })
}
