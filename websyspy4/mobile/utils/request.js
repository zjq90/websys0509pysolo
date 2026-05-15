const BASE_URL = 'http://localhost:8000/api'

function request(options) {
  return new Promise((resolve, reject) => {
    const token = uni.getStorageSync('token')
    
    uni.request({
      url: BASE_URL + options.url,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'Content-Type': 'application/json',
        'Authorization': token ? `Bearer ${token}` : ''
      },
      success: (res) => {
        if (res.statusCode === 200) {
          resolve(res.data)
        } else if (res.statusCode === 401) {
          uni.showToast({
            title: '请重新登录',
            icon: 'none'
          })
          uni.removeStorageSync('token')
          uni.removeStorageSync('user')
          uni.reLaunch({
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

export default request
