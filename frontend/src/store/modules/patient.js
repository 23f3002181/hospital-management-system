import patientService from '../../services/patient'

const state = {
  patient: JSON.parse(localStorage.getItem('patient')) || null,
  appointments: [],
  treatmentHistory: [],
  doctors: [],
  departments: []
}

const getters = {
  currentPatientData: state => state.patient,
  myAppointments: state => state.appointments,
  myTreatmentHistory: state => state.treatmentHistory,
  availableDoctors: state => state.doctors,
  allDepartments: state => state.departments
}

const mutations = {
  SET_PATIENT_DATA(state, patientData) {
    state.currentPatientData = patientData
  },
  SET_APPOINTMENTS(state, appointments) {
    state.appointments = appointments
  },
  SET_TREATMENT_HISTORY(state, history) {
    state.treatmentHistory = history
  },
  SET_DOCTORS(state, doctors) {
    state.doctors = doctors
  },
  SET_DEPARTMENTS(state, departments) {
    state.departments = departments
  },
  ADD_APPOINTMENT(state, appointment) {
    state.appointments.push(appointment)
  },
  CANCEL_APPOINTMENT(state, appointmentId) {
    const appointment = state.appointments.find(a => a.id === appointmentId)
    if (appointment) {
      appointment.status = 'cancelled'
    }
  }
}

const actions = {
  async fetchPatientData({ commit }) {
    try {
      const patientData = await patientService.getPatientProfile()
      commit('SET_PATIENT_DATA', patientData)
      return patientData
    } catch (error) {
      throw error
    }
  },

  async fetchAppointments({ commit }) {
    try {
      const appointments = await patientService.getAppointments()
      commit('SET_APPOINTMENTS', appointments)
      return appointments
    } catch (error) {
      throw error
    }
  },

  async fetchTreatmentHistory({ commit }) {
    try {
      const history = await patientService.getTreatmentHistory()
      commit('SET_TREATMENT_HISTORY', history)
      return history
    } catch (error) {
      throw error
    }
  },

  async fetchDoctors({ commit }, specialization = null) {
    try {
      const doctors = await patientService.getDoctors(specialization)
      commit('SET_DOCTORS', doctors)
      return doctors
    } catch (error) {
      throw error
    }
  },

  async fetchDepartments({ commit }) {
    try {
      const departments = await patientService.getDepartments()
      commit('SET_DEPARTMENTS', departments)
      return departments
    } catch (error) {
      throw error
    }
  },

  async bookAppointment({ commit }, appointmentData) {
    try {
      const appointment = await patientService.bookAppointment(appointmentData)
      commit('ADD_APPOINTMENT', appointment)
      return appointment
    } catch (error) {
      throw error
    }
  },

  async cancelAppointment({ commit }, appointmentId) {
    try {
      await patientService.cancelAppointment(appointmentId)
      commit('CANCEL_APPOINTMENT', appointmentId)
    } catch (error) {
      throw error
    }
  },

  async exportTreatmentHistory() {
    try {
      const result = await patientService.exportTreatmentHistory()
      return result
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