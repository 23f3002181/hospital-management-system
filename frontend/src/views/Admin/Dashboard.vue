<template>
  <div class="admin-dashboard">
    <div class="dashboard-header mb-4">
      <h2>Admin Dashboard</h2>
      <p class="text-muted">Welcome back, {{ currentUser.username }}</p>
    </div>

    <!-- Statistics Cards -->
    <div class="row mb-4">
      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <div class="d-flex justify-content-between align-items-center">
              <div>
                <h6 class="text-muted mb-2">Total Doctors</h6>
                <h2 class="mb-0">{{ statistics.totalDoctors }}</h2>
              </div>
              <div class="stat-icon bg-primary">
                <i class="bi bi-person-badge"></i>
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
                <h2 class="mb-0">{{ statistics.totalPatients }}</h2>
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
                <h6 class="text-muted mb-2">Total Appointments</h6>
                <h2 class="mb-0">{{ statistics.totalAppointments }}</h2>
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
                <router-link to="/admin/doctors" class="btn btn-outline-primary w-100">
                  <i class="bi bi-person-plus me-2"></i>Manage Doctors
                </router-link>
              </div>
              <div class="col-md-3 mb-2">
                <router-link to="/admin/patients" class="btn btn-outline-success w-100">
                  <i class="bi bi-people me-2"></i>View Patients
                </router-link>
              </div>
              <div class="col-md-3 mb-2">
                <router-link to="/admin/appointments" class="btn btn-outline-warning w-100">
                  <i class="bi bi-calendar3 me-2"></i>All Appointments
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

    <!-- Recent Appointments -->
    <div class="row">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Recent Appointments</h5>
          </div>
          <div class="card-body">
            <div v-if="loading" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>
            <div v-else-if="recentAppointments.length === 0" class="text-center py-4 text-muted">
              No appointments found
            </div>
            <div v-else class="table-responsive">
              <table class="table table-hover">
                <thead>
                  <tr>
                    <th>ID</th>
                    <th>Patient</th>
                    <th>Doctor</th>
                    <th>Date</th>
                    <th>Time</th>
                    <th>Status</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="appointment in recentAppointments" :key="appointment.id">
                    <td>{{ appointment.id }}</td>
                    <td>{{ appointment.patient_name }}</td>
                    <td>{{ appointment.doctor_name }}</td>
                    <td>{{ formatDate(appointment.date) }}</td>
                    <td>{{ appointment.time }}</td>
                    <td>
                      <span :class="getStatusBadge(appointment.status)">
                        {{ appointment.status }}
                      </span>
                    </td>
                  </tr>
                </tbody>
              </table>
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
  name: 'AdminDashboard',
  setup() {
    const store = useStore()
    const loading = ref(false)

    const currentUser = computed(() => store.getters['auth/currentUser'])
    const statistics = computed(() => store.getters['admin/dashboardStats'])
    const appointments = computed(() => store.getters['admin/allAppointments'])

    const recentAppointments = computed(() => {
      return appointments.value.slice(0, 10)
    })

    const fetchData = async () => {
      loading.value = true
      try {
        await Promise.all([
          store.dispatch('admin/fetchStatistics'),
          store.dispatch('admin/fetchAppointments')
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
      statistics,
      recentAppointments,
      loading,
      refreshData,
      formatDate,
      getStatusBadge
    }
  }
}
</script>

<style scoped>
.admin-dashboard {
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