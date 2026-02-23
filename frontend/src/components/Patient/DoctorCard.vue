<template>
  <div class="doctor-card" @click="$emit('select-doctor', doctor)">
    <div class="card h-100">
      <div class="card-body">
        <div class="doctor-avatar mb-3">
          <i class="bi bi-person-circle"></i>
        </div>
        <h5 class="card-title">Dr. {{ doctor.firstName }} {{ doctor.lastName }}</h5>
        <p class="card-subtitle text-muted mb-2">
          <span class="badge bg-info">{{ doctor.specialization }}</span>
        </p>
        <div class="doctor-details">
          <div class="detail-item">
            <i class="bi bi-mortarboard"></i>
            <span>{{ doctor.qualification }}</span>
          </div>
          <div class="detail-item">
            <i class="bi bi-briefcase"></i>
            <span>{{ doctor.experience }} years experience</span>
          </div>
          <div v-if="doctor.consultation_fee" class="detail-item">
            <i class="bi bi-currency-dollar"></i>
            <span>₹{{ doctor.consultation_fee }} consultation fee</span>
          </div>
        </div>
        <button class="btn btn-primary btn-sm w-100 mt-3">
          <i class="bi bi-calendar-plus me-2"></i>Book Appointment
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'DoctorCard',
  props: {
    doctor: {
      type: Object,
      required: true
    }
  },
  emits: ['select-doctor']
}
</script>

<style scoped>
.doctor-card {
  cursor: pointer;
  transition: transform 0.3s;
}

.doctor-card:hover {
  transform: translateY(-5px);
}

.doctor-card .card {
  border: 1px solid #e9ecef;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  transition: box-shadow 0.3s;
}

.doctor-card:hover .card {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.doctor-avatar {
  text-align: center;
  font-size: 4rem;
  color: #6c757d;
}

.card-title {
  font-size: 1.2rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
  text-align: center;
}

.card-subtitle {
  text-align: center;
}

.doctor-details {
  margin-top: 15px;
}

.detail-item {
  display: flex;
  align-items: center;
  margin-bottom: 8px;
  font-size: 0.9rem;
  color: #6c757d;
}

.detail-item i {
  width: 20px;
  margin-right: 8px;
  color: #0d6efd;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>