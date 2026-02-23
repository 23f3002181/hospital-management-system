<template>
  <div class="doctor-dashboard">
    <div class="dashboard-header mb-4">
      <h2>Doctor Dashboard</h2>
      <p class="text-muted">Welcome back, Dr. {{ currentUser.firstName }} {{ currentUser.lastName }}</p>
    </div>

    <!-- Statistics Cards -->
    <div class="row mb-4">
      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h6 class="text-muted mb-2">Today's Appointments</h6>
                <h2 class="mb-0">{{ todayAppointmentsCount }}</h2>
              </div>
              <div class="stat-icon bg-primary">
                <i class="bi bi-calendar-day"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h6 class="text-muted mb-2">Total Patients</h6>
                <h2 class="mb-0">{{ totalPatientsCount }}</h2>
              </div>
              <div class="stat-icon bg-success">
                <i class="bi bi-people"></i>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h6 class="text-muted mb-2">Upcoming Appointments</h6>
                <h2 class="mb-0">{{ upcomingAppointmentsCount }}</h2>
              </div>
              <div class="stat-icon bg-warning">
                <i class="bi bi-calendar-check"></i>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Quick Actions -->
    <div class="row mb-4">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Quick Actions</h5>
          </div>
          <div class="card-body">
            <div class="row">
              <div class="col-md-3 mb-2">
                <router-link to="/doctor/appointments" class="btn btn-outline-primary w-100">
                  <i class="bi bi-calendar3 me-2"></i>View All Appointments
                </router-link>
              </div>
              <div class="col-md-3 mb-2">
                <router-link to="/doctor/availability" class="btn btn-outline-success w-100">
                  <i class="bi bi-clock me-2"></i>Set Availability
                </router-link>
              </div>
              <div class="col-md-3 mb-2">
                <button class="btn btn-outline-info w-100" @click="refreshData">
                  <i class="bi bi-arrow-clockwise me-2"></i>Refresh Data
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Today's Appointments -->
    <div class="row mb-4">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white d-flex justify-content-between align-items-center">
            <h5 class="mb-0">Today's Appointments</h5>
            <span class="badge bg-primary">{{ todayAppointments.length }} appointments</span>
          </div>
          <div class="card-body">
            <div v-if="loading" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>

            <div v-else-if="todayAppointments.length === 0" class="text-center py-4 text-muted">
              <i class="bi bi-calendar-x" style="font-size: 3rem;"></i>
              <p class="mt-3">No appointments scheduled for today</p>
            </div>

            <div v-else>
              <div v-for="appointment in todayAppointments" :key="appointment.id" class="appointment-card mb-3">
                <div class="d-flex justify-content-between align-items-start">
                  <div class="flex-grow-1">
                    <h6 class="mb-1">
                      <strong>{{ appointment.patient_name }}</strong>
                      <span :class="getStatusBadge(appointment.status)" class="ms-2">
                        {{ appointment.status }}
                      </span>
                    </h6>
                    <p class="text-muted mb-2">
                      <i class="bi bi-clock me-1"></i>{{ appointment.time }}
                      <i class="bi bi-calendar3 ms-3 me-1"></i>{{ formatDate(appointment.date) }}
                    </p>
                    <p class="mb-0 small text-muted">Patient ID: {{ appointment.patient_id }}</p>
                  </div>
                  <div class="d-flex gap-2">
                    <button
                      v-if="appointment.status === 'booked'"
                      class="btn btn-sm btn-success"
                      @click="showCompleteModal(appointment)"
                    >
                      <i class="bi bi-check-circle me-1"></i>Complete
                    </button>
                    <button
                      class="btn btn-sm btn-outline-primary"
                      @click="viewPatientHistory(appointment.patient_id)"
                    >
                      <i class="bi bi-file-medical me-1"></i>History
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Recent Patients -->
    <div class="row">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Recent Patients</h5>
          </div>
          <div class="card-body">
            <div v-if="patients.length === 0" class="text-center py-4 text-muted">
              <p>No patients assigned yet</p>
            </div>
            <div v-else class="table-responsive">
              <table class="table table-hover">
                <thead>
                  <tr>
                    <th>Patient ID</th>
                    <th>Name</th>
                    <th>Contact</th>
                    <th>Last Visit</th>
                    <th>Actions</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="patient in recentPatients" :key="patient.id">
                    <td>{{ patient.id }}</td>
                    <td>{{ patient.firstName }} {{ patient.lastName }}</td>
                    <td>{{ patient.phone }}</td>
                    <td>{{ patient.lastVisit ? formatDate(patient.lastVisit) : 'N/A' }}</td>
                    <td>
                      <button
                        class="btn btn-sm btn-outline-info"
                        @click="viewPatientHistory(patient.id)"
                      >
                        <i class="bi bi-eye"></i> View
                      </button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Complete Appointment Modal -->
    <div class="modal fade" id="completeModal" tabindex="-1" ref="completeModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Complete Appointment</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <form @submit.prevent="handleCompleteAppointment">
            <div class="modal-body">
              <div v-if="selectedAppointment">
                <div class="mb-3">
                  <strong>Patient:</strong> {{ selectedAppointment.patient_name }}<br>
                  <strong>Date:</strong> {{ formatDate(selectedAppointment.date) }}<br>
                  <strong>Time:</strong> {{ selectedAppointment.time }}
                </div>
                <hr>
                <div class="mb-3">
                  <label class="form-label">Diagnosis</label>
                  <textarea
                    class="form-control"
                    v-model="treatmentForm.diagnosis"
                    rows="3"
                    required
                    placeholder="Enter diagnosis..."
                  ></textarea>
                </div>
                <div class="mb-3">
                  <label class="form-label">Treatment/Prescription</label>
                  <textarea
                    class="form-control"
                    v-model="treatmentForm.prescription"
                    rows="4"
                    required
                    placeholder="Enter treatment details and prescriptions..."
                  ></textarea>
                </div>
                <div class="mb-3">
                  <label class="form-label">Notes</label>
                  <textarea
                    class="form-control"
                    v-model="treatmentForm.notes"
                    rows="3"
                    placeholder="Additional notes (optional)..."
                  ></textarea>
                </div>
                <div class="mb-3">
                  <label class="form-label">Next Visit (Optional)</label>
                  <input
                    type="date"
                    class="form-control"
                    v-model="treatmentForm.nextVisit"
                    :min="minDate"
                  />
                </div>
              </div>
            </div>
            <div class="modal-footer">
              <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">
                Cancel
              </button>
              <button type="submit" class="btn btn-success" :disabled="submitting">
                <span v-if="submitting" class="spinner-border spinner-border-sm me-2"></span>
                Complete Appointment
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'
import { Modal } from 'bootstrap'

export default {
  name: 'DoctorDashboard',
  setup() {
    const store = useStore()
    const router = useRouter()
    const loading = ref(false)
    const submitting = ref(false)
    const completeModalRef = ref(null)
    let completeModal = null

    const selectedAppointment = ref(null)
    const treatmentForm = ref({
      diagnosis: '',
      prescription: '',
      notes: '',
      nextVisit: ''
    })

    const currentUser = computed(() => store.getters['auth/currentUser'])
    const todayAppointments = computed(() => store.getters['doctor/todayAppointments'])
    const upcomingAppointments = computed(() => store.getters['doctor/upcomingAppointments'])
    const patients = computed(() => store.getters['doctor/assignedPatients'])

    const todayAppointmentsCount = computed(() => todayAppointments.value.length)
    const upcomingAppointmentsCount = computed(() => upcomingAppointments.value.length)
    const totalPatientsCount = computed(() => patients.value.length)

    const recentPatients = computed(() => patients.value.slice(0, 5))

    const minDate = computed(() => {
      const today = new Date()
      return today.toISOString().split('T')[0]
    })

    const fetchData = async () => {
      loading.value = true
      try {
        await Promise.all([
          store.dispatch('doctor/fetchAppointments'),
          store.dispatch('doctor/fetchPatients')
        ])
      } catch (error) {
        console.error('Error fetching dashboard data:', error)
      } finally {
        loading.value = false
      }
    }

    const refreshData = () => {
      fetchData()
    }

    const showCompleteModal = (appointment) => {
      selectedAppointment.value = appointment
      resetTreatmentForm()
      completeModal.show()
    }

    const handleCompleteAppointment = async () => {
      submitting.value = true
      try {
        await store.dispatch('doctor/completeAppointment', {
          appointmentId: selectedAppointment.value.id,
          treatmentData: treatmentForm.value
        })
        completeModal.hide()
        await fetchData()
        alert('Appointment completed successfully!')
      } catch (error) {
        console.error('Error completing appointment:', error)
        alert('Failed to complete appointment. Please try again.')
      } finally {
        submitting.value = false
      }
    }

    const viewPatientHistory = (patientId) => {
      router.push(`/doctor/patient/${patientId}`)
    }

    const resetTreatmentForm = () => {
      treatmentForm.value = {
        diagnosis: '',
        prescription: '',
        notes: '',
        nextVisit: ''
      }
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    const getStatusBadge = (status) => {
      const badges = {
        booked: 'badge bg-info',
        completed: 'badge bg-success',
        cancelled: 'badge bg-danger'
      }
      return badges[status.toLowerCase()] || 'badge bg-secondary'
    }

    onMounted(() => {
      fetchData()
      completeModal = new Modal(completeModalRef.value)
    })

    return {
      loading,
      submitting,
      currentUser,
      todayAppointments,
      todayAppointmentsCount,
      upcomingAppointmentsCount,
      totalPatientsCount,
      patients,
      recentPatients,
      selectedAppointment,
      treatmentForm,
      completeModalRef,
      minDate,
      refreshData,
      showCompleteModal,
      handleCompleteAppointment,
      viewPatientHistory,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.doctor-dashboard {
  padding: 20px;
}

.dashboard-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.stat-card {
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  color: white;
}

.appointment-card {
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #0d6efd;
}

.appointment-card:hover {
  background-color: #e9ecef;
}

.table th {
  background-color: #f8f9fa;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.85rem;
  color: #6c757d;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
  text-transform: capitalize;
}
</style>