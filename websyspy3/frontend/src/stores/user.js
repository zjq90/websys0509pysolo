import { defineStore } from 'pinia'
import request from '@/utils/request'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('token') || '',
    user: JSON.parse(localStorage.getItem('user') || '{}')
  }),
  
  actions: {
    async login(username, password) {
      const formData = new FormData()
      formData.append('username', username)
      formData.append('password', password)
      
      const response = await request.post('/auth/login', formData, {
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
      })
      
      this.token = response.access_token
      localStorage.setItem('token', response.access_token)
      
      await this.getUserInfo()
      
      return response
    },
    
    async getUserInfo() {
      const user = await request.get('/auth/me')
      this.user = user
      localStorage.setItem('user', JSON.stringify(user))
      return user
    },
    
    logout() {
      this.token = ''
      this.user = {}
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  }
})
