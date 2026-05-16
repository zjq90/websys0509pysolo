import request from '@/utils/request'

export function login(data) {
  return request({
    url: '/auth/login',
    method: 'post',
    data,
    headers: {
      'Content-Type': 'multipart/form-data'
    }
  })
}

export function getUserInfo() {
  return request({
    url: '/auth/me',
    method: 'get'
  })
}

export function impersonateUser(userId) {
  return request({
    url: `/auth/impersonate/${userId}`,
    method: 'post'
  })
}

export function getPermissions() {
  return request({
    url: '/auth/permissions',
    method: 'get'
  })
}
