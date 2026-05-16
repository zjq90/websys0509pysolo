import request from '@/utils/request'

export function getSemesters(params) {
  return request({
    url: '/semesters',
    method: 'get',
    params
  })
}

export function getSemester(id) {
  return request({
    url: `/semesters/${id}`,
    method: 'get'
  })
}

export function createSemester(data) {
  return request({
    url: '/semesters',
    method: 'post',
    data
  })
}

export function updateSemester(id, data) {
  return request({
    url: `/semesters/${id}`,
    method: 'put',
    data
  })
}

export function deleteSemester(id) {
  return request({
    url: `/semesters/${id}`,
    method: 'delete'
  })
}
