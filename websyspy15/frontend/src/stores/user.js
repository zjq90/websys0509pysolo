import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi } from '@/api'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const userInfo = ref(JSON.parse(localStorage.getItem('user') || 'null'))

  const isLoggedIn = computed(() => !!token.value && !!userInfo.value)
  const isAdmin = computed(() => userInfo.value?.role === 'admin')
  const isPostdoc = computed(() => userInfo.value?.role === 'postdoc')

  async function login(username, password) {
    const res = await authApi.login({ username, password })
    token.value = res.access_token
    userInfo.value = res.user
    localStorage.setItem('token', res.access_token)
    localStorage.setItem('user', JSON.stringify(res.user))
    return res
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  async function fetchProfile() {
    try {
      const res = await authApi.getProfile()
      userInfo.value = res
      localStorage.setItem('user', JSON.stringify(res))
      return res
    } catch (error) {
      logout()
      throw error
    }
  }

  return {
    token,
    userInfo,
    isLoggedIn,
    isAdmin,
    isPostdoc,
    login,
    logout,
    fetchProfile
  }
})
