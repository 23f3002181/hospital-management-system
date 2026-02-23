<template>
  <div class="appointment-card" :class="statusClass">
    <div class="card-header">
      <div class="d-flex justify-content-between align-items-center">
        <h6 class="mb-0">
          <i class="bi bi-person-circle me-2"></i>
          {{ appointment.patient_name }}
        </h6>
        <span :class="getStatusBadge(appointment.status)">
          {{ appointment.status }}
        </span>
      </div>
    </div>
    <div class="card-body">
      <div class="appointment-details">
        <div class="detail-item">
          <i class="bi bi-calendar3"></i>
          <span>{{ formatDate(appointment.date) }}</span>
        </div>
        <div class="detail-item">
          <i class="bi bi-clock"></i>
          <span>{{ appointment.time }}</span>
        </div>
        <div class="detail-item">
          <i class="bi bi-card-text"></i>
          <span>ID: #{{ appointment.id }}</span>
        </div>
      </div>

      <div v-if="appointment.notes" class="mt-3">
        <strong>Notes:</strong>
        <p class="text-muted small mb-0">{{ appointment.notes }}</p>
      </div>

      <div class="action-buttons mt-3">
        <button
          v-if="appointment.status === 'booked'"
          class="btn btn-sm btn-success"
          @click="$emit('complete', appointment)"
        >
          <i class="bi bi-check-circle me-1"></i>Complete
        </button>
        <button
          class="btn btn-sm btn-outline-primary"
          @click="$emit('view-history', appointment.patient_id)"
        >
          <i class="bi bi-file-medical me-1"></i>History
        </button>
        <button
          v-if="appointment.status === 'booked'"
          class="btn btn-sm btn-outline-danger"
          @click="$emit('cancel', appointment)"
        >
          <i class="bi bi-x-circle me-1"></i>Cancel
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AppointmentCard',
  props: {
    appointment: {
      type: Object,
      required: true
    }
  },
  emits: ['complete', 'view-history', 'cancel'],
  computed: {
    statusClass() {
      return `status-${this.appointment.status.toLowerCase()}`
    }
  },
  methods: {
    formatDate(date) {
      return new Date(date).toLocaleDateString('en-US', {
        weekday: 'short',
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
.appointment-card {
  border: 1px solid #e9ecef;
  border-radius: 8px;
  overflow: hidden;
  transition: transform 0.2s, box-shadow 0.2s;
}

.appointment-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.appointment-card.status-booked {
  border-left: 4px solid #0dcaf0;
}

.appointment-card.status-completed {
  border-left: 4px solid #198754;
}

.appointment-card.status-cancelled {
  border-left: 4px solid #dc3545;
}

.card-header {
  background-color: #f8f9fa;
  padding: 15px;
  border-bottom: 1px solid #e9ecef;
}

.card-body {
  padding: 15px;
}

.appointment-details {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.detail-item {
  display: flex;
  align-items: center;
  font-size: 0.9rem;
  color: #6c757d;
}

.detail-item i {
  width: 20px;
  margin-right: 8px;
  color: #0d6efd;
}

.action-buttons {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
  text-transform: capitalize;
}
</style>