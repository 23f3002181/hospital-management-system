import doctorService from '../../services/doctor'

const state = {
  appointments: [],
  patients: [],
  availability: []
}

const getters = {
  todayAppointments: state => {
    const today = new Date().toISOString().split('T')[0]
    return state.appointments.filter(apt => apt.date === today)
  },
  upcomingAppointments: state => state.appointments,
  assignedPatients: state => state.patients,
  myAvailability: state => state.availability
}

const mutations = {
  SET_APPOINTMENTS(state, appointments) {
    state.appointments = appointments
  },
  SET_PATIENTS(state, patients) {
    state.patients = patients
  },
  SET_AVAILABILITY(state, availability) {
    state.availability = availability
  },
  UPDATE_APPOINTMENT(state, updatedAppointment) {
    const index = state.appointments.findIndex(a => a.id === updatedAppointment.id)
    if (index !== -1) {
      state.appointments.splice(index, 1, updatedAppointment)
    }
  }
}

const actions = {
  async fetchAppointments({ commit }) {
    try {
      const appointments = await doctorService.getAppointments()
      commit('SET_APPOINTMENTS', appointments)
      return appointments
    } catch (error) {
      throw error
    }
  },

  async fetchPatients({ commit }) {
    try {
      const patients = await doctorService.getPatients()
      commit('SET_PATIENTS', patients)
      return patients
    } catch (error) {
      throw error
    }
  },

  async fetchAvailability({ commit }) {
    try {
      const availability = await doctorService.getAvailability()
      commit('SET_AVAILABILITY', availability)
      return availability
    } catch (error) {
      throw error
    }
  },

  async updateAvailability({ commit }, availabilityData) {
    try {
      const availability = await doctorService.updateAvailability(availabilityData)
      commit('SET_AVAILABILITY', availability)
      return availability
    } catch (error) {
      throw error
    }
  },

  async completeAppointment({ commit }, { appointmentId, treatmentData }) {
    try {
      const appointment = await doctorService.completeAppointment(appointmentId, treatmentData)
      commit('UPDATE_APPOINTMENT', appointment)
      return appointment
    } catch (error) {
      throw error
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