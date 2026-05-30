import request from '../utils/request'

export const getPostdocList = (params) => request.get('/statistics/postdoc-list', { params })
export const getDimensionAnalysis = (params) => request.get('/statistics/dimension-analysis', { params })
export const getTimeAnalysis = (params) => request.get('/statistics/time-analysis', { params })
export const getOverview = () => request.get('/statistics/overview')
export const exportData = (params) => request.get('/statistics/export', { params, responseType: 'blob' })
