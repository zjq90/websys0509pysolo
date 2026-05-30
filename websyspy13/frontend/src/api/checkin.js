import request from '../utils/request'

export const getCheckinRecords = (params) => request.get('/checkin/records', { params })
export const getDepartmentSummary = () => request.get('/checkin/department-summary')
export const manualCheckin = (data) => request.post('/checkin/manual', data)
export const batchCheckin = (data) => request.post('/checkin/batch', data)
export const batchDeleteCheckin = (data) => request.post('/checkin/batch-delete', data)
export const deleteCheckin = (id) => request.delete(`/checkin/${id}`)
export const getQrcodeInfo = () => request.get('/checkin/qrcode')
export const qrcodeCheckin = (userId) => request.post('/checkin/qrcode-checkin', null, { params: { user_id: userId } })

export const getCheckinNotices = () => request.get('/checkin/notices')
export const getActiveNotices = () => request.get('/checkin/notices/active')
export const createCheckinNotice = (data) => request.post('/checkin/notices', data)
export const updateCheckinNotice = (id, data) => request.put(`/checkin/notices/${id}`, data)
export const deleteCheckinNotice = (id) => request.delete(`/checkin/notices/${id}`)
