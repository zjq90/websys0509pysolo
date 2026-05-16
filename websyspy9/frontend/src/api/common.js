// 通用API
import request from '@/utils/request'

export function getList(apiPath, params) {
  return request({
    url: apiPath,
    method: 'get',
    params
  })
}

export function getDetail(apiPath, id) {
  return request({
    url: `${apiPath}/${id}`,
    method: 'get'
  })
}

export function create(apiPath, data) {
  return request({
    url: apiPath,
    method: 'post',
    data
  })
}

export function update(apiPath, id, data) {
  return request({
    url: `${apiPath}/${id}`,
    method: 'put',
    data
  })
}

export function remove(apiPath, id) {
  return request({
    url: `${apiPath}/${id}`,
    method: 'delete'
  })
}
