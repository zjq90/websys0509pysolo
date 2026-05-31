const BASE_URL = 'http://localhost:8000/api/v1'

class HttpRequest {
  constructor() {
    this.baseURL = BASE_URL
    this.timeout = 15000
  }

  request(options) {
    return new Promise((resolve, reject) => {
      const { url, method = 'GET', data = {}, params = {} } = options
      
      let fullUrl = this.baseURL + url
      
      if (params && Object.keys(params).length > 0) {
        const queryString = Object.keys(params)
          .map(key => `${encodeURIComponent(key)}=${encodeURIComponent(params[key])}`)
          .join('&')
        fullUrl += '?' + queryString
      }

      uni.showLoading({ title: '加载中...', mask: true })

      uni.request({
        url: fullUrl,
        method: method.toUpperCase(),
        data: data,
        timeout: this.timeout,
        header: {
          'Content-Type': 'application/json'
        },
        success: (res) => {
          uni.hideLoading()
          if (res.statusCode >= 200 && res.statusCode < 300) {
            resolve(res.data)
          } else {
            const errMsg = res.data?.detail || `请求失败: ${res.statusCode}`
            uni.showToast({ title: errMsg, icon: 'none' })
            reject(new Error(errMsg))
          }
        },
        fail: (err) => {
          uni.hideLoading()
          let errMsg = '网络连接失败，请检查网络'
          if (err.errMsg.includes('timeout')) {
            errMsg = '请求超时，请稍后重试'
          }
          uni.showToast({ title: errMsg, icon: 'none' })
          reject(err)
        }
      })
    })
  }

  get(url, params = {}) {
    return this.request({ url, method: 'GET', params })
  }

  post(url, data = {}) {
    return this.request({ url, method: 'POST', data })
  }

  put(url, data = {}) {
    return this.request({ url, method: 'PUT', data })
  }

  delete(url, data = {}) {
    return this.request({ url, method: 'DELETE', data })
  }
}

const request = new HttpRequest()

export default request
