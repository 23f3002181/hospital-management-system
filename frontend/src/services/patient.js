import api from './api'

export default {
  // Appointments
  async getAppointments() {
    const response = await api.get('/patient/appointments')
    return response.data
  },

  async bookAppointment(appointmentData) {
    const response = await api.post('/patient/appointments', appointmentData)
    return response.data
  },

  async cancelAppointment(appointmentId) {
    const response = await api.put(`/patient/appointments/${appointmentId}/cancel`)
    return response.data
  },

  // Treatment History
  async getTreatmentHistory() {
    const response = await api.get('/patient/treatment-history')
    return response.data
  },

  async exportTreatmentHistory() {
    const response = await api.post('/patient/export-treatment')
    return response.data
  },

  async checkExportStatus(taskId) {
    const response = await api.get(`/patient/export-status/${taskId}`)
    return response.data
  },

  // Doctors
  async getDoctors(specialization = null) {
    let url = '/patient/doctors'
    if (specialization) {
      url += `?specialization=${specialization}`
    }
    const response = await api.get(url)
    return response.data
  },

  async getDoctorAvailability(doctorId) {
    const response = await api.get(`/patient/doctors/${doctorId}/availability`)
    return response.data
  },

  // Departments
  async getDepartments() {
    const response = await api.get('/patient/departments')
    return response.data
  },

  // Profile
  async getProfile() {
    const response = await api.get('/patient/profile')
    return response.data
  },

  async updateProfile(profileData) {
    const response = await api.put('/patient/profile', profileData)
    return response.data
  }
}