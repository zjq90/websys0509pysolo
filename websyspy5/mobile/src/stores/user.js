import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi } from '../utils/api'

export const useUserStore = defineStore('user', () => {
  const token = ref(uni.getStorageSync('token') || '')
  const userInfo = ref(uni.getStorageSync('userInfo') ? JSON.parse(uni.getStorageSync('userInfo')) : null)
  const isLoggedIn = computed(() => !!token.value && !!userInfo.value)

  const login = async (username, password) => {
    try {
      const res = await authApi.login({ username, password })
      token.value = res.access_token
      uni.setStorageSync('token', res.access_token)
      
      const userRes = await authApi.getUserInfo()
      userInfo.value = userRes
      uni.setStorageSync('userInfo', JSON.stringify(userRes))
      
      return { success: true }
    } catch (error) {
      return { success: false, message: error.data?.detail || '登录失败' }
    }
  }

  const logout = () => {
    token.value = ''
    userInfo.value = null
    uni.removeStorageSync('token')
    uni.removeStorageSync('userInfo')
    uni.reLaunch({ url: '/pages/login/login' })
  }

  const checkLogin = () => {
    if (token.value && !userInfo.value) {
      fetchUserInfo()
    }
  }

  const fetchUserInfo = async () => {
    try {
      const res = await authApi.getUserInfo()
      userInfo.value = res
      uni.setStorageSync('userInfo', JSON.stringify(res))
    } catch (error) {
      logout()
    }
  }

  const isAdmin = computed(() => {
    return userInfo.value?.role === 'admin'
  })

  const isCollegeAdmin = computed(() => {
    return userInfo.value?.role === 'college_admin'
  })

  const isStudent = computed(() => {
    return userInfo.value?.role === 'student'
  })

  return {
    token,
    userInfo,
    isLoggedIn,
    isAdmin,
    isCollegeAdmin,
    isStudent,
    login,
    logout,
    checkLogin,
    fetchUserInfo
  }
})
