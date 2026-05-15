const BASE_URL = '/api'

const request = (url, method = 'GET', data = {}) => {
    const token = uni.getStorageSync('token')
    
    return new Promise((resolve, reject) => {
        uni.request({
            url: BASE_URL + url,
            method: method,
            data: data,
            header: {
                'Content-Type': 'application/json',
                'Authorization': token ? `Bearer ${token}` : ''
            },
            success: (res) => {
                if (res.statusCode === 200) {
                    resolve(res.data)
                } else if (res.statusCode === 401) {
                    uni.removeStorageSync('token')
                    uni.removeStorageSync('user')
                    uni.redirectTo({
                        url: '/pages/login/login'
                    })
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
                    title: '网络错误',
                    icon: 'none'
                })
                reject(err)
            }
        })
    })
}

export const login = (username, password) => {
    return request('/auth/login', 'POST', { username, password })
}

export const getStudentInfo = () => {
    return request('/students/my/info', 'GET')
}

export const getEducationRecords = () => {
    return request('/profile/education', 'GET')
}

export const getAwards = () => {
    return request('/profile/awards', 'GET')
}

export const getPapers = () => {
    return request('/profile/papers', 'GET')
}

export const getStatistics = () => {
    return request('/students/statistics/summary', 'GET')
}

export default request
