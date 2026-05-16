import { defineStore } from 'pinia'
import { login, getUserInfo, impersonateUser } from '@/api/auth'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    userInfo: null,
    permissions: []
  }),
  
  actions: {
    async login(username, password) {
      try {
        const formData = new FormData()
        formData.append('username', username)
        formData.append('password', password)
        const response = await login(formData)
        this.token = response.access_token
        localStorage.setItem('token', response.access_token)
        await this.getUserInfo()
        return response
      } catch (error) {
        throw error
      }
    },
    
    async getUserInfo() {
      try {
        const response = await getUserInfo()
        this.userInfo = response
        return response
      } catch (error) {
        throw error
      }
    },
    
    async impersonateUser(userId) {
      try {
        const response = await impersonateUser(userId)
        this.token = response.access_token
        localStorage.setItem('token', response.access_token)
        await this.getUserInfo()
        return response
      } catch (error) {
        throw error
      }
    },
    
    logout() {
      this.token = ''
      this.userInfo = null
      this.permissions = []
      localStorage.removeItem('token')
    }
  }
})
