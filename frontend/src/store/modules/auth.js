import authService from '../../services/auth'

const state = {
  user: JSON.parse(localStorage.getItem('user')) || null,
  token: localStorage.getItem('token') || null,
  role: localStorage.getItem('role') || null
}

const getters = {
  isAuthenticated: state => !!state.token,
  currentUser: state => state.user,
  userRole: state => state.role,
  getToken: state => state.token
}

const mutations = {
  SET_USER(state, user) {
    state.user = user
    localStorage.setItem('user', JSON.stringify(user))
  },
  SET_TOKEN(state, token) {
    state.token = token
    localStorage.setItem('token', token)
  },
  SET_ROLE(state, role) {
    state.role = role
    localStorage.setItem('role', role)
  },
  LOGOUT(state) {
    state.user = null
    state.token = null
    state.role = null
    localStorage.removeItem('user')
    localStorage.removeItem('token')
    localStorage.removeItem('role')
  }
}

const actions = {
  async login({ commit }, credentials) {
    try {
      const response = await authService.login(credentials)
      commit('SET_USER', response.user)
      commit('SET_TOKEN', response.token)
      commit('SET_ROLE', response.user.role)
      return response
    } catch (error) {
      throw error
    }
  },

  async register({ commit }, userData) {
    try {
      const response = await authService.register(userData)
      commit('SET_USER', response.user)
      commit('SET_TOKEN', response.token)
      commit('SET_ROLE', response.user.role)
      return response
    } catch (error) {
      throw error
    }
  },

  async logout({ commit }) {
    try {
      // Optional: Call backend logout endpoint
      await authService.logout()
    } catch (error) {
      console.error('Logout API call failed:', error)
      // Continue with logout even if API call fails
    } finally {
      // Clear all auth data
      commit('LOGOUT')
    }
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}