import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000
})

export const generatePredictions = (data) => api.post('/predict/generate', data)
export const getHistory = (limit) => api.get('/history', { params: { limit } })
export const importHistory = (data) => api.post('/history/import', data)
export const updateHistory = () => api.post('/history/update')
export const getPredictions = (params) => api.get('/predictions', { params })
export const checkPrediction = (id) => api.post(`/predictions/${id}/check`)
export const getStatistics = () => api.get('/statistics')
export const exportCombinations = (data) => api.post('/combinations/export', data, { responseType: 'blob' })
export const getMandelInfo = () => api.get('/info/mandel')

export default api
