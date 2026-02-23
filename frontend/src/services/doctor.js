import api from './api'

export default {
  // Appointments
  async getAppointments() {
    const response = await api.get('/doctor/appointments')
    return response.data
  },

  async completeAppointment(appointmentId, treatmentData) {
    const response = await api.post(`/doctor/appointments/${appointmentId}/complete`, treatmentData)
    return response.data
  },

  async cancelAppointment(appointmentId) {
    const response = await api.post(`/doctor/appointments/${appointmentId}/cancel`)
    return response.data
  },

  // Patients
  async getPatients() {
    const response = await api.get('/doctor/patients')
    return response.data
  },

  async getPatientHistory(patientId) {
    const response = await api.get(`/doctor/patients/${patientId}/history`)
    return response.data
  },

  // Availability
  async getAvailability() {
    const response = await api.get('/doctor/availability')
    return response.data
  },

  async updateAvailability(availabilityData) {
    const response = await api.post('/doctor/availability', availabilityData)
    return response.data
  }
}