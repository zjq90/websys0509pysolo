import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/utils/request'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))

  const isLoggedIn = computed(() => !!token.value)
  const userRole = computed(() => user.value?.role || '')
  const userName = computed(() => user.value?.real_name || '')

  function setToken(newToken) {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  function setUser(newUser) {
    user.value = newUser
    localStorage.setItem('user', JSON.stringify(newUser))
  }

  function logout() {
    token.value = ''
    user.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  async function login(username, password) {
    try {
      const response = await api.post('/auth/login', {
        username: username,
        password: password
      })
      setToken(response.access_token)
      setUser(response.user)
      return response
    } catch (error) {
      throw error
    }
  }

  async function fetchCurrentUser() {
    try {
      const response = await api.get('/auth/me')
      setUser(response)
      return response
    } catch (error) {
      throw error
    }
  }

  return {
    token,
    user,
    isLoggedIn,
    userRole,
    userName,
    setToken,
    setUser,
    logout,
    login,
    fetchCurrentUser
  }
})
