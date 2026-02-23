import adminService from '../../services/admin'

const state = {
  doctors: [],
  patients: [],
  appointments: [],
  statistics: {
    totalDoctors: 0,
    totalPatients: 0,
    totalAppointments: 0
  }
}

const getters = {
  allDoctors: state => state.doctors,
  allPatients: state => state.patients,
  allAppointments: state => state.appointments,
  dashboardStats: state => state.statistics
}

const mutations = {
  SET_DOCTORS(state, doctors) {
    state.doctors = doctors
  },
  SET_PATIENTS(state, patients) {
    state.patients = patients
  },
  SET_APPOINTMENTS(state, appointments) {
    state.appointments = appointments
  },
  SET_STATISTICS(state, stats) {
    state.statistics = stats
  },
  ADD_DOCTOR(state, doctor) {
    state.doctors.push(doctor)
  },
  UPDATE_DOCTOR(state, updatedDoctor) {
    const index = state.doctors.findIndex(d => d.id === updatedDoctor.id)
    if (index !== -1) {
      state.doctors.splice(index, 1, updatedDoctor)
    }
  },
  DELETE_DOCTOR(state, doctorId) {
    state.doctors = state.doctors.filter(d => d.id !== doctorId)
  }
}

const actions = {
  async fetchDoctors({ commit }) {
    try {
      const doctors = await adminService.getDoctors()
      commit('SET_DOCTORS', doctors)
      return doctors
    } catch (error) {
      throw error
    }
  },

  async fetchPatients({ commit }) {
    try {
      const patients = await adminService.getPatients()
      commit('SET_PATIENTS', patients)
      return patients
    } catch (error) {
      throw error
    }
  },

  async fetchAppointments({ commit }) {
    try {
      const appointments = await adminService.getAllAppointments()
      commit('SET_APPOINTMENTS', appointments)
      return appointments
    } catch (error) {
      throw error
    }
  },

  async fetchStatistics({ commit }) {
    try {
      const stats = await adminService.getStatistics()
      commit('SET_STATISTICS', stats)
      return stats
    } catch (error) {
      throw error
    }
  },

  async addDoctor({ commit }, doctorData) {
    try {
      const doctor = await adminService.addDoctor(doctorData)
      commit('ADD_DOCTOR', doctor)
      return doctor
    } catch (error) {
      throw error
    }
  },

  async updateDoctor({ commit }, { id, data }) {
    try {
      const doctor = await adminService.updateDoctor(id, data)
      commit('UPDATE_DOCTOR', doctor)
      return doctor
    } catch (error) {
      throw error
    }
  },

  async deleteDoctor({ commit }, doctorId) {
    try {
      await adminService.deleteDoctor(doctorId)
      commit('DELETE_DOCTOR', doctorId)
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