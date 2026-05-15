import { createStore } from 'vuex'
import api from '@/utils/api'

export default createStore({
  state: {
    token: localStorage.getItem('token') || '',
    user: JSON.parse(localStorage.getItem('user') || 'null'),
    studentInfo: null
  },
  getters: {
    isLoggedIn: state => !!state.token,
    userRole: state => state.user?.role,
    userName: state => state.user?.username
  },
  mutations: {
    SET_TOKEN(state, token) {
      state.token = token
      if (token) {
        localStorage.setItem('token', token)
      } else {
        localStorage.removeItem('token')
      }
    },
    SET_USER(state, user) {
      state.user = user
      if (user) {
        localStorage.setItem('user', JSON.stringify(user))
      } else {
        localStorage.removeItem('user')
      }
    },
    SET_STUDENT_INFO(state, info) {
      state.studentInfo = info
    },
    LOGOUT(state) {
      state.token = ''
      state.user = null
      state.studentInfo = null
      localStorage.removeItem('token')
      localStorage.removeItem('user')
    }
  },
  actions: {
    async login({ commit }, credentials) {
      const response = await api.post('/auth/login', new URLSearchParams({
        username: credentials.username,
        password: credentials.password
      }), {
        headers: {
          'Content-Type': 'application/x-www-form-urlencoded'
        }
      })
      commit('SET_TOKEN', response.data.access_token)
      commit('SET_USER', response.data.user)
      return response.data
    },
    async getCurrentUser({ commit }) {
      const response = await api.get('/auth/me')
      commit('SET_USER', response.data)
      return response.data
    },
    async getStudentInfo({ commit, state }) {
      if (state.user?.role === 'student') {
        const response = await api.get('/auth/me/student-info')
        commit('SET_STUDENT_INFO', response.data)
        return response.data
      }
    },
    logout({ commit }) {
      commit('LOGOUT')
    }
  },
  modules: {}
})
