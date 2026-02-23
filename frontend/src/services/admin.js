import api from './api'

export default {
  // Statistics
  async getStatistics() {
    const response = await api.get('/admin/statistics')
    return response.data
  },

  // Doctors
  async getDoctors() {
    const response = await api.get('/admin/doctors')
    return response.data
  },

  async addDoctor(doctorData) {
    const response = await api.post('/admin/doctors', doctorData)
    return response.data
  },

  async updateDoctor(id, doctorData) {
    const response = await api.put(`/admin/doctors/${id}`, doctorData)
    return response.data
  },

  async deleteDoctor(id) {
    const response = await api.delete(`/admin/doctors/${id}`)
    return response.data
  },

  async searchDoctors(query) {
    const response = await api.get(`/admin/doctors/search?q=${query}`)
    return response.data
  },

  // Patients
  async getPatients() {
    const response = await api.get('/admin/patients')
    return response.data
  },

  async searchPatients(query) {
    const response = await api.get(`/admin/patients/search?q=${query}`)
    return response.data
  },

  async deletePatient(id) {
    const response = await api.delete(`/admin/patients/${id}`)
    return response.data
  },

  // Appointments
  async getAllAppointments() {
    const response = await api.get('/admin/appointments')
    return response.data
  }
}