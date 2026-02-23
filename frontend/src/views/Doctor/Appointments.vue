<template>
  <div class="doctor-appointments">
    <div class="page-header mb-4">
      <h2>My Appointments</h2>
      <p class="text-muted">Manage all your appointments</p>
    </div>

    <!-- Filter Tabs -->
    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <ul class="nav nav-pills">
          <li class="nav-item">
            <a
              class="nav-link"
              :class="{ active: activeTab === 'all' }"
              href="#"
              @click.prevent="activeTab = 'all'"
            >
              All Appointments
            </a>
          </li>
          <li class="nav-item">
            <a
              class="nav-link"
              :class="{ active: activeTab === 'today' }"
              href="#"
              @click.prevent="activeTab = 'today'"
            >
              Today
            </a>
          </li>
          <li class="nav-item">
            <a
              class="nav-link"
              :class="{ active: activeTab === 'upcoming' }"
              href="#"
              @click.prevent="activeTab = 'upcoming'"
            >
              Upcoming
            </a>
          </li>
          <li class="nav-item">
            <a
              class="nav-link"
              :class="{ active: activeTab === 'completed' }"
              href="#"
              @click.prevent="activeTab = 'completed'"
            >
              Completed
            </a>
          </li>
        </ul>
      </div>
    </div>

    <!-- Appointments List -->
    <div class="card shadow-sm">
      <div class="card-body">
        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-else-if="filteredAppointments.length === 0" class="text-center py-5 text-muted">
          <i class="bi bi-calendar-x" style="font-size: 3rem;"></i>
          <p class="mt-3">No appointments found</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover">
            <thead>
              <tr>
                <th>ID</th>
                <th>Patient Name</th>
                <th>Date</th>
                <th>Time</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="appointment in filteredAppointments" :key="appointment.id">
                <td>{{ appointment.id }}</td>
                <td>
                  <strong>{{ appointment.patient_name }}</strong><br>
                  <small class="text-muted">ID: {{ appointment.patient_id }}</small>
                </td>
                <td>{{ formatDate(appointment.date) }}</td>
                <td>{{ appointment.time }}</td>
                <td>
                  <span :class="getStatusBadge(appointment.status)">
                    {{ appointment.status }}
                  </span>
                </td>
                <td>
                  <div class="btn-group" role="group">
                    <button
                      v-if="appointment.status === 'booked'"
                      class="btn btn-sm btn-success"
                      @click="showCompleteModal(appointment)"
                    >
                      <i class="bi bi-check-circle"></i> Complete
                    </button>
                    <button
                      v-if="appointment.status === 'booked'"
                      class="btn btn-sm btn-danger"
                      @click="cancelAppointment(appointment)"
                    >
                      <i class="bi bi-x-circle"></i> Cancel
                    </button>
                    <button
                      class="btn btn-sm btn-outline-info"
                      @click="viewPatientHistory(appointment.patient_id)"
                    >
                      <i class="bi bi-file-medical"></i> History
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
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
                <div class="alert alert-info">
                  <strong>Patient:</strong> {{ selectedAppointment.patient_name }}<br>
                  <strong>Date:</strong> {{ formatDate(selectedAppointment.date) }}<br>
                  <strong>Time:</strong> {{ selectedAppointment.time }}
                </div>

                <div class="mb-3">
                  <label class="form-label">Diagnosis <span class="text-danger">*</span></label>
                  <textarea
                    class="form-control"
                    v-model="treatmentForm.diagnosis"
                    rows="3"
                    required
                    placeholder="Enter diagnosis..."
                  ></textarea>
                </div>

                <div class="mb-3">
                  <label class="form-label">Treatment/Prescription <span class="text-danger">*</span></label>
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
  name: 'DoctorAppointments',
  setup() {
    const store = useStore()
    const router = useRouter()
    const loading = ref(false)
    const submitting = ref(false)
    const activeTab = ref('all')
    const completeModalRef = ref(null)
    let completeModal = null

    const selectedAppointment = ref(null)
    const treatmentForm = ref({
      diagnosis: '',
      prescription: '',
      notes: '',
      nextVisit: ''
    })

    const appointments = computed(() => store.getters['doctor/upcomingAppointments'])

    const filteredAppointments = computed(() => {
      const today = new Date().toISOString().split('T')[0]

      switch (activeTab.value) {
        case 'today':
          return appointments.value.filter(apt => apt.date === today)
        case 'upcoming':
          return appointments.value.filter(apt => apt.date >= today && apt.status === 'booked')
        case 'completed':
          return appointments.value.filter(apt => apt.status === 'completed')
        default:
          return appointments.value
      }
    })

    const minDate = computed(() => {
      const today = new Date()
      return today.toISOString().split('T')[0]
    })

    const fetchAppointments = async () => {
      loading.value = true
      try {
        await store.dispatch('doctor/fetchAppointments')
      } catch (error) {
        console.error('Error fetching appointments:', error)
      } finally {
        loading.value = false
      }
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
        await fetchAppointments()
        alert('Appointment completed successfully!')
      } catch (error) {
        console.error('Error completing appointment:', error)
        alert('Failed to complete appointment. Please try again.')
      } finally {
        submitting.value = false
      }
    }

    const cancelAppointment = async (appointment) => {
      if (confirm(`Are you sure you want to cancel this appointment with ${appointment.patient_name}?`)) {
        try {
          await store.dispatch('doctor/cancelAppointment', appointment.id)
          await fetchAppointments()
          alert('Appointment cancelled successfully')
        } catch (error) {
          console.error('Error cancelling appointment:', error)
          alert('Failed to cancel appointment. Please try again.')
        }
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
      fetchAppointments()
      completeModal = new Modal(completeModalRef.value)
    })

    return {
      loading,
      submitting,
      activeTab,
      appointments,
      filteredAppointments,
      selectedAppointment,
      treatmentForm,
      completeModalRef,
      minDate,
      showCompleteModal,
      handleCompleteAppointment,
      cancelAppointment,
      viewPatientHistory,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.doctor-appointments {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.nav-pills .nav-link {
  color: #6c757d;
  font-weight: 500;
}

.nav-pills .nav-link.active {
  background-color: #0d6efd;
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

.btn-group .btn {
  margin-right: 5px;
}
</style>