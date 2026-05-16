import { reactive } from 'vue'

const state = reactive({
  token: localStorage.getItem('token') || '',
  role: localStorage.getItem('role') || '',
  username: localStorage.getItem('username') || ''
})

export function useUserStore() {
  const setToken = (token, role, username) => {
    state.token = token
    state.role = role
    state.username = username
    localStorage.setItem('token', token)
    localStorage.setItem('role', role)
    localStorage.setItem('username', username)
  }

  const logout = () => {
    state.token = ''
    state.role = ''
    state.username = ''
    localStorage.removeItem('token')
    localStorage.removeItem('role')
    localStorage.removeItem('username')
  }

  return {
    state,
    setToken,
    logout
  }
}
