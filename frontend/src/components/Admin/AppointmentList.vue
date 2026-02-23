<template>
  <div class="appointment-list">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">Recent Appointments</h5>
      <router-link to="/admin/appointments" class="btn btn-sm btn-outline-primary">
        View All
      </router-link>
    </div>

    <div v-if="appointments.length === 0" class="text-center py-4 text-muted">
      <i class="bi bi-calendar-x" style="font-size: 2rem;"></i>
      <p class="mt-2">No appointments found</p>
    </div>

    <div v-else class="appointment-items">
      <div
        v-for="appointment in appointments"
        :key="appointment.id"
        class="appointment-item"
      >
        <div class="d-flex justify-content-between align-items-start">
          <div class="flex-grow-1">
            <div class="d-flex align-items-center mb-2">
              <h6 class="mb-0 me-2">
                {{ appointment.patient_name }}
              </h6>
              <i class="bi bi-arrow-right mx-2 text-muted"></i>
              <h6 class="mb-0">Dr. {{ appointment.doctor_name }}</h6>
            </div>
            <div class="text-muted small">
              <i class="bi bi-calendar3 me-1"></i>
              {{ formatDate(appointment.date) }}
              <i class="bi bi-clock ms-3 me-1"></i>
              {{ appointment.time }}
            </div>
          </div>
          <span :class="getStatusBadge(appointment.status)">
            {{ appointment.status }}
          </span>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AppointmentList',
  props: {
    appointments: {
      type: Array,
      required: true
    }
  },
  methods: {
    formatDate(date) {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    },
    getStatusBadge(status) {
      const badges = {
        booked: 'badge bg-info',
        completed: 'badge bg-success',
        cancelled: 'badge bg-danger'
      }
      return badges[status.toLowerCase()] || 'badge bg-secondary'
    }
  }
}
</script>

<style scoped>
.appointment-item {
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
  margin-bottom: 10px;
  border-left: 4px solid #0d6efd;
}

.appointment-item:hover {
  background-color: #e9ecef;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
  text-transform: capitalize;
}
</style>