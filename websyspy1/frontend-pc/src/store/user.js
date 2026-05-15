import { defineStore } from 'pinia'
import { login, getCurrentUser } from '@/api/auth'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    user: JSON.parse(localStorage.getItem('user') || '{}')
  }),
  
  actions: {
    async login(username, password) {
      try {
        const response = await login(username, password)
        this.token = response.access_token
        this.user = response.user
        localStorage.setItem('token', response.access_token)
        localStorage.setItem('user', JSON.stringify(response.user))
        return response
      } catch (error) {
        throw error
      }
    },
    
    logout() {
      this.token = ''
      this.user = {}
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    },
    
    async fetchCurrentUser() {
      try {
        const response = await getCurrentUser()
        this.user = response
        localStorage.setItem('user', JSON.stringify(response))
        return response
      } catch (error) {
        throw error
      }
    }
  }
})
