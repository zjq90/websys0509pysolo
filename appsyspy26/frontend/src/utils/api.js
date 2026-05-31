import request from './request'

const api = {
  getDashboardStats() {
    return request.get('/bills/dashboard/stats')
  },

  getProperties(params = {}) {
    return request.get('/properties', params)
  },

  getPropertyGroups(params = {}) {
    return request.get('/properties/groups', params)
  },

  getProperty(id) {
    return request.get(`/properties/${id}`)
  },

  createProperty(data) {
    return request.post('/properties', data)
  },

  updateProperty(id, data) {
    return request.put(`/properties/${id}`, data)
  },

  deleteProperty(id) {
    return request.delete(`/properties/${id}`)
  },

  getTenants(params = {}) {
    return request.get('/tenants', params)
  },

  getTenant(id) {
    return request.get(`/tenants/${id}`)
  },

  createTenant(data) {
    return request.post('/tenants', data)
  },

  updateTenant(id, data) {
    return request.put(`/tenants/${id}`, data)
  },

  deleteTenant(id) {
    return request.delete(`/tenants/${id}`)
  },

  importTenants(data) {
    return request.post('/tenants/import', data)
  },

  getContracts(params = {}) {
    return request.get('/contracts', params)
  },

  getContract(id) {
    return request.get(`/contracts/${id}`)
  },

  createContract(data) {
    return request.post('/contracts', data)
  },

  updateContract(id, data) {
    return request.put(`/contracts/${id}`, data)
  },

  deleteContract(id) {
    return request.delete(`/contracts/${id}`)
  },

  getBills(params = {}) {
    return request.get('/bills', params)
  },

  getBill(id) {
    return request.get(`/bills/${id}`)
  },

  createBill(data) {
    return request.post('/bills', data)
  },

  updateBill(id, data) {
    return request.put(`/bills/${id}`, data)
  },

  generateBills(params = {}) {
    return request.post('/bills/generate-batch', {}, params)
  },

  recordPayment(billId, data) {
    return request.post(`/bills/${billId}/pay`, data)
  },

  getBillPayments(billId) {
    return request.get(`/bills/${billId}/payments`)
  },

  getMonthlyReport(params) {
    return request.get('/bills/reports/monthly', params)
  },

  exportExcel(params) {
    return request.get('/bills/export/excel', params)
  },

  exportPdf(billId) {
    return request.get(`/bills/export/pdf`, { bill_id: billId })
  },

  getReminders(params = {}) {
    return request.get('/reminders', params)
  },

  createReminder(data) {
    return request.post('/reminders', data)
  },

  generateAutoReminders() {
    return request.post('/reminders/generate-auto')
  },

  sendReminders(data) {
    return request.post('/reminders/send', data)
  },

  batchSendReminders(data) {
    return request.post('/reminders/batch-send', data)
  },

  sendSms(phone, message) {
    return request.post(`/reminders/send-sms/${phone}`, { message })
  },

  getReminderTemplates(params = {}) {
    return request.get('/reminders/templates', params)
  },

  initTemplates() {
    return request.post('/reminders/templates/init')
  },

  createReminderTemplate(data) {
    return request.post('/reminders/templates', data)
  },

  updateReminderTemplate(id, data) {
    return request.put(`/reminders/templates/${id}`, data)
  },

  deleteReminderTemplate(id) {
    return request.delete(`/reminders/templates/${id}`)
  },

  getUtilityReadings(params = {}) {
    return request.get('/utilities/readings', params)
  },

  createUtilityReading(data) {
    return request.post('/utilities/readings', data)
  },

  getUtilityPrices(params = {}) {
    return request.get('/utilities/prices', params)
  },

  createUtilityPrice(data) {
    return request.post('/utilities/prices', data)
  },

  calculateUtility(data) {
    return request.post('/utilities/calculate', data)
  },

  getUtilityBills(params = {}) {
    return request.get('/utilities/bills', params)
  },

  createUtilityBill(data) {
    return request.post('/utilities/bills', data)
  },

  splitUtilityBill(params) {
    return request.post('/utilities/bills/split', {}, params)
  },

  getMaintenances(params = {}) {
    return request.get('/maintenance', params)
  },

  getMaintenance(id) {
    return request.get(`/maintenance/${id}`)
  },

  createMaintenance(data) {
    return request.post('/maintenance', data)
  },

  updateMaintenance(id, data) {
    return request.put(`/maintenance/${id}`, data)
  },

  deleteMaintenance(id) {
    return request.delete(`/maintenance/${id}`)
  },

  getMemos(params = {}) {
    return request.get('/maintenance/memos', params)
  },

  getUpcomingMemos(params = {}) {
    return request.get('/maintenance/memos/upcoming', params)
  },

  createMemo(data) {
    return request.post('/maintenance/memos', data)
  },

  updateMemo(id, data) {
    return request.put(`/maintenance/memos/${id}`, data)
  },

  deleteMemo(id) {
    return request.delete(`/maintenance/memos/${id}`)
  },

  getCommunications(params = {}) {
    return request.get('/maintenance/communications', params)
  },

  createCommunication(data) {
    return request.post('/maintenance/communications', data)
  }
}

export default api
