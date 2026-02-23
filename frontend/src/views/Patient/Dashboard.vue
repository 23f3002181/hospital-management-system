<template>
  <div class="patient-dashboard">
    <div class="dashboard-header mb-4">
      <h2>Patient Dashboard</h2>
      <p class="text-muted">Welcome back, {{ currentUser.firstName }} {{ currentUser.lastName }}</p>
    </div>

    <!-- Quick Actions -->
    <div class="row mb-4">
      <div class="col-md-3 mb-3">
        <router-link to="/patient/book-appointment" class="action-card card border-0 shadow-sm text-decoration-none">
          <div class="card-body text-center">
            <div class="action-icon bg-primary mb-3">
              <i class="bi bi-calendar-plus"></i>
            </div>
            <h5>Book Appointment</h5>
            <p class="text-muted small">Schedule a new appointment</p>
          </div>
        </router-link>
      </div>

      <div class="col-md-3 mb-3">
        <router-link to="/patient/appointments" class="action-card card border-0 shadow-sm text-decoration-none">
          <div class="card-body text-center">
            <div class="action-icon bg-success mb-3">
              <i class="bi bi-calendar-check"></i>
            </div>
            <h5>My Appointments</h5>
            <p class="text-muted small">View all appointments</p>
          </div>
        </router-link>
      </div>

      <div class="col-md-3 mb-3">
        <router-link to="/patient/history" class="action-card card border-0 shadow-sm text-decoration-none">
          <div class="card-body text-center">
            <div class="action-icon bg-info mb-3">
              <i class="bi bi-file-medical"></i>
            </div>
            <h5>Medical History</h5>
            <p class="text-muted small">View treatment records</p>
          </div>
        </router-link>
      </div>

      <div class="col-md-3 mb-3">
        <router-link to="/patient/profile" class="action-card card border-0 shadow-sm text-decoration-none">
          <div class="card-body text-center">
            <div class="action-icon bg-warning mb-3">
              <i class="bi bi-person-circle"></i>
            </div>
            <h5>My Profile</h5>
            <p class="text-muted small">Edit your information</p>
          </div>
        </router-link>
      </div>
    </div>

    <!-- Upcoming Appointments -->
    <div class="row mb-4">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white d-flex justify-content-between align-items-center">
            <h5 class="mb-0">Upcoming Appointments</h5>
            <router-link to="/patient/appointments" class="btn btn-sm btn-outline-primary">
              View All
            </router-link>
          </div>
          <div class="card-body">
            <div v-if="loading" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>

            <div v-else-if="upcomingAppointments.length === 0" class="text-center py-4 text-muted">
              <i class="bi bi-calendar-x" style="font-size: 3rem;"></i>
              <p class="mt-3">No upcoming appointments</p>
              <router-link to="/patient/book-appointment" class="btn btn-primary mt-2">
                Book Your First Appointment
              </router-link>
            </div>

            <div v-else>
              <div v-for="appointment in upcomingAppointments.slice(0, 3)" :key="appointment.id" class="appointment-card mb-3">
                <div class="d-flex justify-content-between align-items-start">
                  <div class="flex-grow-1">
                    <h6 class="mb-1">
                      <strong>Dr. {{ appointment.doctor_name }}</strong>
                      <span class="badge bg-info ms-2">{{ appointment.specialization }}</span>
                    </h6>
                    <p class="text-muted mb-2">
                      <i class="bi bi-calendar3 me-1"></i>{{ formatDate(appointment.date) }}
                      <i class="bi bi-clock ms-3 me-1"></i>{{ appointment.time }}
                    </p>
                    <p class="mb-0">
                      <span :class="getStatusBadge(appointment.status)">
                        {{ appointment.status }}
                      </span>
                    </p>
                  </div>
                  <div>
                    <button
                      v-if="appointment.status === 'booked'"
                      class="btn btn-sm btn-outline-danger"
                      @click="cancelAppointment(appointment)"
                    >
                      Cancel
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Available Departments -->
    <div class="row">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Available Departments</h5>
          </div>
          <div class="card-body">
            <div v-if="loadingDepartments" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>

            <div v-else-if="departments.length === 0" class="text-center py-4 text-muted">
              <p>No departments available</p>
            </div>

            <div v-else class="row">
              <div v-for="dept in departments" :key="dept.id" class="col-md-4 mb-3">
                <div class="department-card card h-100">
                  <div class="card-body">
                    <h6 class="card-title">{{ dept.name }}</h6>
                    <p class="card-text small text-muted">{{ dept.description }}</p>
                    <div class="d-flex justify-content-between align-items-center">
                      <span class="badge bg-primary">{{ dept.doctors_count }} Doctors</span>
                      <router-link
                        :to="`/patient/book-appointment?department=${dept.id}`"
                        class="btn btn-sm btn-outline-primary"
                      >
                        Book
                      </router-link>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'

export default {
  name: 'PatientDashboard',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const loadingDepartments = ref(false)

    const currentUser = computed(() => store.getters['auth/currentUser'])
    const appointments = computed(() => store.getters['patient/myAppointments'])
    const departments = computed(() => store.getters['patient/allDepartments'])

    const upcomingAppointments = computed(() => {
      const today = new Date().toISOString().split('T')[0]
      return appointments.value
        .filter(apt => apt.date >= today && apt.status === 'booked')
        .sort((a, b) => new Date(a.date) - new Date(b.date))
    })

    const fetchData = async () => {
      loading.value = true
      loadingDepartments.value = true
      try {
        await Promise.all([
          store.dispatch('patient/fetchAppointments'),
          store.dispatch('patient/fetchDepartments')
        ])
      } catch (error) {
        console.error('Error fetching dashboard data:', error)
      } finally {
        loading.value = false
        loadingDepartments.value = false
      }
    }

    const cancelAppointment = async (appointment) => {
      if (confirm(`Are you sure you want to cancel this appointment with Dr. ${appointment.doctor_name}?`)) {
        try {
          await store.dispatch('patient/cancelAppointment', appointment.id)
          await store.dispatch('patient/fetchAppointments')
          alert('Appointment cancelled successfully')
        } catch (error) {
          console.error('Error cancelling appointment:', error)
          alert('Failed to cancel appointment. Please try again.')
        }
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
    })

    return {
      currentUser,
      loading,
      loadingDepartments,
      upcomingAppointments,
      departments,
      cancelAppointment,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.patient-dashboard {
  padding: 20px;
}

.dashboard-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.action-card {
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: pointer;
}

.action-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2) !important;
}

.action-card h5 {
  color: #2c3e50;
  font-size: 1.1rem;
  margin-bottom: 0.5rem;
}

.action-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: white;
  margin: 0 auto;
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

.department-card {
  transition: transform 0.3s;
  border: 1px solid #e9ecef;
}

.department-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
  text-transform: capitalize;
}
</style>