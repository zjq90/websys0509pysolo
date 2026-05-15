const config = {
  development: {
    H5: {
      baseURL: '/api',
    },
    APP: {
      baseURL: 'http://10.0.2.2:8000/api',
    },
    MP: {
      baseURL: 'http://localhost:8000/api',
    }
  },
  production: {
    H5: {
      baseURL: '/api',
    },
    APP: {
      baseURL: 'http://your-production-ip:8000/api',
    },
    MP: {
      baseURL: 'http://your-production-ip:8000/api',
    }
  }
}

const env = process.env.NODE_ENV || 'development'

const getPlatform = () => {
  // #ifdef H5
  return 'H5'
  // #endif
  
  // #ifdef APP-PLUS
  return 'APP'
  // #endif
  
  // #ifdef MP-WEIXIN
  return 'MP'
  // #endif
  
  return 'H5'
}

const platform = getPlatform()
const BASE_URL = config[env][platform].baseURL

console.log(`[Request] 环境: ${env}, 平台: ${platform}, API地址: ${BASE_URL}`)

export const request = (options) => {
  return new Promise((resolve, reject) => {
    const token = uni.getStorageSync('token')
    const requestUrl = BASE_URL + options.url
    
    console.log(`[Request] ${options.method || 'GET'} ${requestUrl}`)
    if (options.data) {
      console.log('[Request] 请求参数:', options.data)
    }
    
    uni.request({
      url: requestUrl,
      method: options.method || 'GET',
      data: options.data || {},
      header: {
        'Content-Type': 'application/json',
        ...(token ? { 'Authorization': `Bearer ${token}` } : {})
      },
      success: (res) => {
        console.log(`[Response] ${requestUrl}`, res.statusCode, res.data)
        
        if (res.statusCode === 200) {
          resolve(res.data)
        } else if (res.statusCode === 401) {
          uni.removeStorageSync('token')
          uni.removeStorageSync('userInfo')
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
          const errorMsg = res.data?.detail || res.data?.message || `请求失败 (${res.statusCode})`
          uni.showToast({
            title: errorMsg,
            icon: 'none'
          })
          reject(res)
        }
      },
      fail: (err) => {
        console.error('[Request Error]', err)
        console.error('[Request Error] 可能的原因:')
        console.error('  1. 后端服务未启动 (http://localhost:8000)')
        console.error('  2. 网络连接问题')
        console.error('  3. APP端IP地址配置错误')
        console.error('  4. 后端服务地址不可达')
        
        uni.showModal({
          title: '网络请求失败',
          content: `无法连接到服务器\n\n请检查：\n1. 后端服务是否启动\n2. 网络连接是否正常\n3. API地址配置是否正确\n\n当前API地址:\n${BASE_URL}`,
          showCancel: false,
          confirmText: '知道了'
        })
        reject(err)
      }
    })
  })
}

export const api = {
  login: (data) => request({ url: '/auth/login', method: 'POST', data }),
  getCurrentUser: () => request({ url: '/auth/me' }),
  
  getTrainingPrograms: () => request({ url: '/training-programs' }),
  getTrainingProgram: (id) => request({ url: `/training-programs/${id}` }),
  
  getPersonalPlans: () => request({ url: '/personal-plans/my' }),
  createPersonalPlan: (data) => request({ url: '/personal-plans', method: 'POST', data }),
  updatePersonalPlan: (id, data) => request({ url: `/personal-plans/${id}`, method: 'PUT', data }),
  
  getGrades: () => request({ url: '/grades/my' }),
  getAllGrades: () => request({ url: '/grades' }),
  updateGrade: (id, data) => request({ url: `/grades/${id}`, method: 'PUT', data }),
  
  getTheses: () => request({ url: '/theses/my' }),
  getAllTheses: () => request({ url: '/theses' }),
  createThesis: (data) => request({ url: '/theses', method: 'POST', data }),
  updateThesis: (id, data) => request({ url: `/theses/${id}`, method: 'PUT', data }),
  
  getEvaluations: () => request({ url: '/evaluations/my' }),
  
  getJointTrainingCourses: () => request({ url: '/joint-training/my-courses' }),
  
  getStudents: () => request({ url: '/students' }),
  getCourses: () => request({ url: '/courses' })
}

export default {
  BASE_URL,
  request,
  api
}
