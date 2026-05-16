const BASE_URL = 'http://localhost:8000'

class HttpRequest {
    constructor() {
        this.baseUrl = BASE_URL
    }

    request(options) {
        return new Promise((resolve, reject) => {
            const token = uni.getStorageSync('token')
            uni.request({
                url: this.baseUrl + options.url,
                method: options.method || 'GET',
                data: options.data || {},
                header: {
                    'Content-Type': 'application/json',
                    'Authorization': token ? `Bearer ${token}` : '',
                    ...options.header
                },
                success: (res) => {
                    if (res.statusCode === 200) {
                        resolve(res.data)
                    } else if (res.statusCode === 401) {
                        uni.removeStorageSync('token')
                        uni.removeStorageSync('role')
                        uni.showToast({
                            title: '登录已过期，请重新登录',
                            icon: 'none'
                        })
                        setTimeout(() => {
                            uni.reLaunch({
                                url: '/pages/login/login'
                            })
                        }, 1500)
                        reject(res)
                    } else {
                        uni.showToast({
                            title: res.data.detail || '请求失败',
                            icon: 'none'
                        })
                        reject(res)
                    }
                },
                fail: (err) => {
                    uni.showToast({
                        title: '网络连接失败',
                        icon: 'none'
                    })
                    reject(err)
                }
            })
        })
    }

    get(url, data = {}) {
        return this.request({
            url,
            method: 'GET',
            data
        })
    }

    post(url, data = {}) {
        return this.request({
            url,
            method: 'POST',
            data
        })
    }

    put(url, data = {}) {
        return this.request({
            url,
            method: 'PUT',
            data
        })
    }

    delete(url, data = {}) {
        return this.request({
            url,
            method: 'DELETE',
            data
        })
    }
}

const http = new HttpRequest()

export const api = {
    login: (data) => http.post('/api/auth/login', data),
    
    getScholarshipTypes: () => http.get('/api/scholarship/types'),
    getScholarshipApplications: () => http.get('/api/scholarship/applications'),
    applyScholarship: (data) => http.post('/api/scholarship/applications', data),
    reviewScholarship: (id, data) => http.put(`/api/scholarship/applications/${id}/review`, data),
    
    getStipendTypes: () => http.get('/api/scholarship/stipend/types'),
    getStipendApplications: () => http.get('/api/scholarship/stipend/applications'),
    applyStipend: (data) => http.post('/api/scholarship/stipend/applications', data),
    
    getAssistantPositions: () => http.get('/api/assistant/positions'),
    getAssistantApplications: () => http.get('/api/assistant/applications'),
    applyAssistant: (data) => http.post('/api/assistant/applications', data),
    reviewAssistant: (id, data) => http.put(`/api/assistant/applications/${id}/review`, data),
    paySalary: (data) => http.post('/api/assistant/salary/pay', data),
    
    getPoliticalStatus: (studentId) => http.get(`/api/political/students/${studentId}`),
    getPoliticalChanges: (studentId) => http.get(`/api/political/changes?student_id=${studentId}`),
    getPoliticalStats: () => http.get('/api/political/stats'),
    
    getLoanConfigs: () => http.get('/api/loan/configs'),
    getLoanApplications: () => http.get('/api/loan/applications'),
    applyLoan: (data) => http.post('/api/loan/applications', data),
    reviewLoan: (id, data) => http.put(`/api/loan/applications/${id}/review`, data),
    getLoanStats: () => http.get('/api/loan/stats'),
    
    getLeaveApplications: () => http.get('/api/leave/applications'),
    applyLeave: (data) => http.post('/api/leave/applications', data),
    reviewLeave: (id, data) => http.put(`/api/leave/applications/${id}/review`, data),
    cancelLeave: (id) => http.put(`/api/leave/applications/${id}/cancel`),
}

export default http
