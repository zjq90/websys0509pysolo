import { defineStore } from 'pinia'
import api from '@/utils/api'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    user: JSON.parse(localStorage.getItem('user') || 'null')
  }),

  getters: {
    isLoggedIn: (state) => !!state.token,
    isAdmin: (state) => state.user?.user_type === '管理员'
  },

  actions: {
    async login(username, password) {
      try {
        const response = await api.post('/auth/login/json', {
          username: username,
          password: password
        })
        
        this.token = response.access_token
        this.user = response.user
        
        localStorage.setItem('token', response.access_token)
        localStorage.setItem('user', JSON.stringify(response.user))
        
        return response
      } catch (error) {
        console.error('登录请求失败:', error)
        throw error
      }
    },

    async logout() {
      this.token = ''
      this.user = null
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    },

    async fetchUserProfile() {
      try {
        const response = await api.get('/auth/me')
        this.user = response
        localStorage.setItem('user', JSON.stringify(response))
        return response
      } catch (error) {
        throw error
      }
    }
  }
})
