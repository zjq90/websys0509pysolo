import request from './request.js'

export const generatePredictions = (data) => request({
  url: '/predict/generate',
  method: 'POST',
  data
})

export const getHistoryData = (limit) => request({
  url: `/history?limit=${limit || 50}`
})

export const updateHistoryData = () => request({
  url: '/history/update',
  method: 'POST'
})

export const getPredictionRecords = (page, pageSize) => request({
  url: `/predictions?page=${page || 1}&page_size=${pageSize || 20}`
})

export const checkPredictionHit = (id) => request({
  url: `/predictions/${id}/check`,
  method: 'POST'
})

export const getMandelInfo = () => request({
  url: '/info/mandel'
})

export const exportCombinations = (data) => request({
  url: '/combinations/export',
  method: 'POST',
  data
})
