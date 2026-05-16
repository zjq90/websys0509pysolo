import request from '@/utils/request'

export function getClassrooms(params) {
  return request({
    url: '/classrooms',
    method: 'get',
    params
  })
}

export function getClassroom(id) {
  return request({
    url: `/classrooms/${id}`,
    method: 'get'
  })
}

export function createClassroom(data) {
  return request({
    url: '/classrooms',
    method: 'post',
    data
  })
}

export function updateClassroom(id, data) {
  return request({
    url: `/classrooms/${id}`,
    method: 'put',
    data
  })
}

export function deleteClassroom(id) {
  return request({
    url: `/classrooms/${id}`,
    method: 'delete'
  })
}
