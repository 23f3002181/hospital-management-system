const state = {
  currentAppointment: null
}

const getters = {
  getCurrentAppointment: state => state.currentAppointment
}

const mutations = {
  SET_CURRENT_APPOINTMENT(state, appointment) {
    state.currentAppointment = appointment
  }
}

const actions = {
  setCurrentAppointment({ commit }, appointment) {
    commit('SET_CURRENT_APPOINTMENT', appointment)
  }
}

export default {
  namespaced: true,
  state,
  getters,
  mutations,
  actions
}