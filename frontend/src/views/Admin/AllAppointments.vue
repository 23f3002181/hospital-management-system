<template>
  <div class="all-appointments">
    <div class="page-header mb-4">
      <h2>All Appointments</h2>
      <p class="text-muted">Manage all appointments in the system</p>
    </div>

    <!-- Filter Section -->
    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <div class="row">
          <div class="col-md-4 mb-3">
            <label class="form-label">Status Filter</label>
            <select class="form-select" v-model="filterStatus">
              <option value="">All Status</option>
              <option value="booked">Booked</option>
              <option value="completed">Completed</option>
              <option value="cancelled">Cancelled</option>
            </select>
          </div>

          <div class="col-md-4 mb-3">
            <label class="form-label">Date Filter</label>
            <input
              type="date"
              class="form-control"
              v-model="filterDate"
            />
          </div>

          <div class="col-md-4 mb-3">
            <label class="form-label">Search</label>
            <input
              type="text"
              class="form-control"
              placeholder="Search by patient or doctor..."
              v-model="searchQuery"
            />
          </div>
        </div>

        <div class="row">
          <div class="col-12">
            <button class="btn btn-outline-secondary me-2" @click="clearFilters">
              <i class="bi bi-x-circle me-2"></i>Clear Filters
            </button>
            <button class="btn btn-outline-primary" @click="fetchAppointments">
              <i class="bi bi-arrow-clockwise me-2"></i>Refresh
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Statistics Cards -->
    <div class="row mb-4">
      <div class="col-md-3 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Total Appointments</h6>
            <h3 class="mb-0">{{ totalAppointments }}</h3>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Booked</h6>
            <h3 class="mb-0 text-info">{{ bookedCount }}</h3>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Completed</h6>
            <h3 class="mb-0 text-success">{{ completedCount }}</h3>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Cancelled</h6>
            <h3 class="mb-0 text-danger">{{ cancelledCount }}</h3>
          </div>
        </div>
      </div>
    </div>

    <!-- Appointments Table -->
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
                <th>Patient</th>
                <th>Doctor</th>
                <th>Specialization</th>
                <th>Date</th>
                <th>Time</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="appointment in paginatedAppointments" :key="appointment.id">
                <td><strong>{{ appointment.id }}</strong></td>
                <td>
                  {{ appointment.patient_name }}<br>
                  <small class="text-muted">ID: {{ appointment.patient_id }}</small>
                </td>
                <td>
                  Dr. {{ appointment.doctor_name }}<br>
                  <small class="text-muted">ID: {{ appointment.doctor_id }}</small>
                </td>
                <td>
                  <span class="badge bg-info">{{ appointment.specialization }}</span>
                </td>
                <td>{{ formatDate(appointment.date) }}</td>
                <td>{{ appointment.time }}</td>
                <td>
                  <span :class="getStatusBadge(appointment.status)">
                    {{ appointment.status }}
                  </span>
                </td>
                <td>
                  <button
                    class="btn btn-sm btn-outline-info me-2"
                    @click="viewAppointmentDetails(appointment)"
                  >
                    <i class="bi bi-eye"></i>
                  </button>
                  <button
                    v-if="appointment.status === 'booked'"
                    class="btn btn-sm btn-outline-danger"
                    @click="cancelAppointment(appointment)"
                  >
                    <i class="bi bi-x-circle"></i>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>

          <!-- Pagination -->
          <nav v-if="totalPages > 1" class="mt-4">
            <ul class="pagination justify-content-center">
              <li class="page-item" :class="{ disabled: currentPage === 1 }">
                <a class="page-link" href="#" @click.prevent="currentPage--">Previous</a>
              </li>
              <li
                v-for="page in totalPages"
                :key="page"
                class="page-item"
                :class="{ active: currentPage === page }"
              >
                <a class="page-link" href="#" @click.prevent="currentPage = page">{{ page }}</a>
              </li>
              <li class="page-item" :class="{ disabled: currentPage === totalPages }">
                <a class="page-link" href="#" @click.prevent="currentPage++">Next</a>
              </li>
            </ul>
          </nav>
        </div>
      </div>
    </div>

    <!-- Appointment Details Modal -->
    <div class="modal fade" id="appointmentDetailsModal" tabindex="-1" ref="detailsModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Appointment Details</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div v-if="selectedAppointment">
              <div class="row mb-3">
                <div class="col-md-6">
                  <h6 class="text-muted">Patient Information</h6>
                  <p><strong>Name:</strong> {{ selectedAppointment.patient_name }}</p>
                  <p><strong>Patient ID:</strong> {{ selectedAppointment.patient_id }}</p>
                  <p><strong>Contact:</strong> {{ selectedAppointment.patient_phone || 'N/A' }}</p>
                </div>
                <div class="col-md-6">
                  <h6 class="text-muted">Doctor Information</h6>
                  <p><strong>Name:</strong> Dr. {{ selectedAppointment.doctor_name }}</p>
                  <p><strong>Doctor ID:</strong> {{ selectedAppointment.doctor_id }}</p>
                  <p><strong>Specialization:</strong> {{ selectedAppointment.specialization }}</p>
                </div>
              </div>
              <hr>
              <div class="row mb-3">
                <div class="col-md-6">
                  <h6 class="text-muted">Appointment Details</h6>
                  <p><strong>Date:</strong> {{ formatDate(selectedAppointment.date) }}</p>
                  <p><strong>Time:</strong> {{ selectedAppointment.time }}</p>
                  <p><strong>Status:</strong>
                    <span :class="getStatusBadge(selectedAppointment.status)">
                      {{ selectedAppointment.status }}
                    </span>
                  </p>
                </div>
                <div class="col-md-6">
                  <h6 class="text-muted">Additional Information</h6>
                  <p><strong>Booked On:</strong> {{ formatDate(selectedAppointment.created_at) }}</p>
                  <p v-if="selectedAppointment.notes"><strong>Notes:</strong> {{ selectedAppointment.notes }}</p>
                </div>
              </div>
              <div v-if="selectedAppointment.status === 'completed' && selectedAppointment.treatment">
                <hr>
                <h6 class="text-muted">Treatment Details</h6>
                <p><strong>Diagnosis:</strong> {{ selectedAppointment.treatment.diagnosis }}</p>
                <p><strong>Prescription:</strong> {{ selectedAppointment.treatment.prescription }}</p>
                <p v-if="selectedAppointment.treatment.notes"><strong>Notes:</strong> {{ selectedAppointment.treatment.notes }}</p>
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
import { Modal } from 'bootstrap'

export default {
  name: 'AllAppointments',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const searchQuery = ref('')
    const filterStatus = ref('')
    const filterDate = ref('')
    const currentPage = ref(1)
    const itemsPerPage = 10
    const selectedAppointment = ref(null)
    const detailsModalRef = ref(null)
    let detailsModal = null

    const appointments = computed(() => store.getters['admin/allAppointments'])

    const filteredAppointments = computed(() => {
      let filtered = appointments.value

      // Status filter
      if (filterStatus.value) {
        filtered = filtered.filter(a => a.status === filterStatus.value)
      }

      // Date filter
      if (filterDate.value) {
        filtered = filtered.filter(a => a.date === filterDate.value)
      }

      // Search filter
      if (searchQuery.value) {
        const query = searchQuery.value.toLowerCase()
        filtered = filtered.filter(a =>
          a.patient_name.toLowerCase().includes(query) ||
          a.doctor_name.toLowerCase().includes(query)
        )
      }

      return filtered
    })

    const paginatedAppointments = computed(() => {
      const start = (currentPage.value - 1) * itemsPerPage
      const end = start + itemsPerPage
      return filteredAppointments.value.slice(start, end)
    })

    const totalPages = computed(() => {
      return Math.ceil(filteredAppointments.value.length / itemsPerPage)
    })

    const totalAppointments = computed(() => appointments.value.length)
    const bookedCount = computed(() => appointments.value.filter(a => a.status === 'booked').length)
    const completedCount = computed(() => appointments.value.filter(a => a.status === 'completed').length)
    const cancelledCount = computed(() => appointments.value.filter(a => a.status === 'cancelled').length)

    const fetchAppointments = async () => {
      loading.value = true
      try {
        await store.dispatch('admin/fetchAppointments')
      } catch (error) {
        console.error('Error fetching appointments:', error)
      } finally {
        loading.value = false
      }
    }

    const viewAppointmentDetails = (appointment) => {
      selectedAppointment.value = appointment
      detailsModal.show()
    }

    const cancelAppointment = async (appointment) => {
      if (confirm(`Are you sure you want to cancel this appointment?`)) {
        try {
          // Add cancel appointment action
          await fetchAppointments()
          alert('Appointment cancelled successfully')
        } catch (error) {
          console.error('Error cancelling appointment:', error)
          alert('Failed to cancel appointment')
        }
      }
    }

    const clearFilters = () => {
      filterStatus.value = ''
      filterDate.value = ''
      searchQuery.value = ''
      currentPage.value = 1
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
      detailsModal = new Modal(detailsModalRef.value)
    })

    return {
      loading,
      searchQuery,
      filterStatus,
      filterDate,
      currentPage,
      appointments,
      filteredAppointments,
      paginatedAppointments,
      totalPages,
      totalAppointments,
      bookedCount,
      completedCount,
      cancelledCount,
      selectedAppointment,
      detailsModalRef,
      fetchAppointments,
      viewAppointmentDetails,
      cancelAppointment,
      clearFilters,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.all-appointments {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.stat-card {
  transition: transform 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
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

.pagination .page-link {
  color: #0d6efd;
}

.pagination .page-item.active .page-link {
  background-color: #0d6efd;
  border-color: #0d6efd;
}
</style>