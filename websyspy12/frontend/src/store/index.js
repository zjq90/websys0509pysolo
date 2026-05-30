import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authAPI, commonAPI } from '@/api'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const unreadCount = ref(0)
  const currentRole = ref(localStorage.getItem('currentRole') || '')

  const isLoggedIn = computed(() => !!token.value && !!user.value)
  const userRole = computed(() => currentRole.value || user.value?.role || '')
  const userName = computed(() => user.value?.real_name || '')
  const realRole = computed(() => user.value?.role || '')
  const roleLabel = computed(() => {
    const labels = { admin: '管理员', advisor: '导师', student: '学生' }
    return labels[userRole.value] || ''
  })

  async function login(username, password) {
    try {
      const response = await authAPI.login({ username, password })
      token.value = response.access_token
      user.value = response.user
      currentRole.value = response.user.role
      localStorage.setItem('token', response.access_token)
      localStorage.setItem('user', JSON.stringify(response.user))
      localStorage.setItem('currentRole', response.user.role)
      await fetchUnreadCount()
      return response
    } catch (error) {
      throw error
    }
  }

  function logout() {
    token.value = ''
    user.value = null
    currentRole.value = ''
    unreadCount.value = 0
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    localStorage.removeItem('currentRole')
  }

  function switchRole(role) {
    currentRole.value = role
    localStorage.setItem('currentRole', role)
  }

  function getDashboardPath(role) {
    const paths = {
      admin: '/admin/dashboard',
      advisor: '/advisor/dashboard',
      student: '/student/dashboard'
    }
    return paths[role] || '/portal'
  }

  async function fetchCurrentUser() {
    try {
      const response = await authAPI.getCurrentUser()
      user.value = response
      localStorage.setItem('user', JSON.stringify(response))
      return response
    } catch (error) {
      logout()
      throw error
    }
  }

  async function fetchUnreadCount() {
    try {
      const response = await commonAPI.getUnreadCount()
      unreadCount.value = response.unread_count
      return response
    } catch (error) {
      console.error('获取未读消息数失败:', error)
    }
  }

  async function markAllRead() {
    try {
      await commonAPI.markAllRead()
      unreadCount.value = 0
    } catch (error) {
      console.error('标记全部已读失败:', error)
    }
  }

  return {
    token,
    user,
    unreadCount,
    currentRole,
    isLoggedIn,
    userRole,
    userName,
    realRole,
    roleLabel,
    login,
    logout,
    switchRole,
    getDashboardPath,
    fetchCurrentUser,
    fetchUnreadCount,
    markAllRead
  }
})
