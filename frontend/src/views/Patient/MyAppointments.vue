<template>
  <div class="my-appointments">
    <div class="page-header mb-4">
      <h2>My Appointments</h2>
      <p class="text-muted">View and manage your appointments</p>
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
          <li class="nav-item">
            <a
              class="nav-link"
              :class="{ active: activeTab === 'cancelled' }"
              href="#"
              @click.prevent="activeTab = 'cancelled'"
            >
              Cancelled
            </a>
          </li>
        </ul>
      </div>
    </div>

    <!-- Appointments List -->
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="filteredAppointments.length === 0" class="card shadow-sm">
      <div class="card-body text-center py-5 text-muted">
        <i class="bi bi-calendar-x" style="font-size: 3rem;"></i>
        <p class="mt-3">No appointments found</p>
        <router-link to="/patient/book-appointment" class="btn btn-primary mt-2">
          Book Appointment
        </router-link>
      </div>
    </div>

    <div v-else>
      <div v-for="appointment in filteredAppointments" :key="appointment.id" class="card shadow-sm mb-3">
        <div class="card-body">
          <div class="row align-items-center">
            <div class="col-md-8">
              <div class="d-flex align-items-start">
                <div class="doctor-icon me-3">
                  <i class="bi bi-person-circle"></i>
                </div>
                <div class="flex-grow-1">
                  <h5 class="mb-1">Dr. {{ appointment.doctor_name }}</h5>
                  <p class="text-muted mb-2">
                    <span class="badge bg-info">{{ appointment.specialization }}</span>
                  </p>
                  <p class="mb-1">
                    <i class="bi bi-calendar3 me-2"></i>
                    <strong>{{ formatDate(appointment.date) }}</strong>
                  </p>
                  <p class="mb-1">
                    <i class="bi bi-clock me-2"></i>
                    {{ appointment.time }}
                  </p>
                  <p class="mb-0">
                    <i class="bi bi-hospital me-2"></i>
                    Appointment ID: #{{ appointment.id }}
                  </p>
                </div>
              </div>
            </div>
            <div class="col-md-4 text-md-end mt-3 mt-md-0">
              <div class="mb-3">
                <span :class="getStatusBadge(appointment.status)" class="px-3 py-2">
                  {{ appointment.status }}
                </span>
              </div>
              <div class="d-flex flex-column gap-2">
                <button
                  v-if="appointment.status === 'booked'"
                  class="btn btn-sm btn-outline-primary"
                  @click="rescheduleAppointment(appointment)"
                >
                  <i class="bi bi-calendar-event me-1"></i>Reschedule
                </button>
                <button
                  v-if="appointment.status === 'booked'"
                  class="btn btn-sm btn-outline-danger"
                  @click="cancelAppointment(appointment)"
                >
                  <i class="bi bi-x-circle me-1"></i>Cancel
                </button>
                <button
                  v-if="appointment.status === 'completed'"
                  class="btn btn-sm btn-outline-info"
                  @click="viewTreatmentDetails(appointment)"
                >
                  <i class="bi bi-file-medical me-1"></i>View Treatment
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Treatment Details Modal -->
    <div class="modal fade" id="treatmentModal" tabindex="-1" ref="treatmentModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Treatment Details</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div v-if="selectedAppointment">
              <div class="mb-3">
                <h6 class="text-muted">Appointment Information</h6>
                <p><strong>Doctor:</strong> Dr. {{ selectedAppointment.doctor_name }}</p>
                <p><strong>Date:</strong> {{ formatDate(selectedAppointment.date) }}</p>
                <p><strong>Time:</strong> {{ selectedAppointment.time }}</p>
              </div>
              <hr>
              <div v-if="selectedAppointment.treatment">
                <h6 class="text-muted">Treatment Details</h6>
                <div class="mb-3">
                  <strong>Diagnosis:</strong>
                  <p class="ms-3">{{ selectedAppointment.treatment.diagnosis }}</p>
                </div>
                <div class="mb-3">
                  <strong>Prescription:</strong>
                  <p class="ms-3">{{ selectedAppointment.treatment.prescription }}</p>
                </div>
                <div v-if="selectedAppointment.treatment.notes" class="mb-3">
                  <strong>Notes:</strong>
                  <p class="ms-3">{{ selectedAppointment.treatment.notes }}</p>
                </div>
                <div v-if="selectedAppointment.treatment.next_visit">
                  <strong>Next Visit:</strong>
                  <p class="ms-3">{{ formatDate(selectedAppointment.treatment.next_visit) }}</p>
                </div>
              </div>
              <div v-else>
                <p class="text-muted">No treatment details available</p>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          </div>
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
  name: 'MyAppointments',
  setup() {
    const store = useStore()
    const router = useRouter()
    const loading = ref(false)
    const activeTab = ref('all')
    const selectedAppointment = ref(null)
    const treatmentModalRef = ref(null)
    let treatmentModal = null

    const appointments = computed(() => store.getters['patient/myAppointments'])

    const filteredAppointments = computed(() => {
      const today = new Date().toISOString().split('T')[0]

      switch (activeTab.value) {
        case 'upcoming':
          return appointments.value
            .filter(apt => apt.date >= today && apt.status === 'booked')
            .sort((a, b) => new Date(a.date) - new Date(b.date))
        case 'completed':
          return appointments.value
            .filter(apt => apt.status === 'completed')
            .sort((a, b) => new Date(b.date) - new Date(a.date))
        case 'cancelled':
          return appointments.value
            .filter(apt => apt.status === 'cancelled')
            .sort((a, b) => new Date(b.date) - new Date(a.date))
        default:
          return appointments.value.sort((a, b) => new Date(b.date) - new Date(a.date))
      }
    })

    const fetchAppointments = async () => {
      loading.value = true
      try {
        await store.dispatch('patient/fetchAppointments')
      } catch (error) {
        console.error('Error fetching appointments:', error)
      } finally {
        loading.value = false
      }
    }

    const rescheduleAppointment = (appointment) => {
      // Navigate to booking page with pre-selected doctor
      router.push({
        path: '/patient/book-appointment',
        query: { doctorId: appointment.doctor_id }
      })
    }

    const cancelAppointment = async (appointment) => {
      if (confirm(`Are you sure you want to cancel this appointment with Dr. ${appointment.doctor_name}?`)) {
        try {
          await store.dispatch('patient/cancelAppointment', appointment.id)
          await fetchAppointments()
          alert('Appointment cancelled successfully')
        } catch (error) {
          console.error('Error cancelling appointment:', error)
          alert('Failed to cancel appointment. Please try again.')
        }
      }
    }

    const viewTreatmentDetails = (appointment) => {
      selectedAppointment.value = appointment
      treatmentModal.show()
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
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
      treatmentModal = new Modal(treatmentModalRef.value)
    })

    return {
      loading,
      activeTab,
      appointments,
      filteredAppointments,
      selectedAppointment,
      treatmentModalRef,
      rescheduleAppointment,
      cancelAppointment,
      viewTreatmentDetails,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.my-appointments {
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

.doctor-icon {
  font-size: 3rem;
  color: #6c757d;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
  text-transform: capitalize;
}

.card {
  transition: transform 0.2s;
}

.card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1) !important;
}
</style>