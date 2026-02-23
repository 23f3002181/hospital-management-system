<template>
  <div class="treatment-card">
    <div class="card">
      <div class="card-header">
        <div class="d-flex justify-content-between align-items-center">
          <div>
            <h6 class="mb-0">
              <i class="bi bi-calendar3 me-2"></i>
              {{ formatDate(treatment.visit_date) }}
            </h6>
          </div>
          <span class="badge bg-success">Completed</span>
        </div>
        <p class="text-muted mb-0 mt-1">
          <i class="bi bi-person-badge me-2"></i>
          Dr. {{ treatment.doctor_name }} - {{ treatment.specialization }}
        </p>
      </div>
      <div class="card-body">
        <div class="treatment-section mb-3">
          <h6 class="section-title">
            <i class="bi bi-clipboard-pulse me-2"></i>Diagnosis
          </h6>
          <p class="section-content">{{ treatment.diagnosis }}</p>
        </div>

        <div class="treatment-section mb-3">
          <h6 class="section-title">
            <i class="bi bi-capsule me-2"></i>Prescription
          </h6>
          <p class="section-content">{{ treatment.prescription }}</p>
        </div>

        <div v-if="treatment.notes" class="treatment-section mb-3">
          <h6 class="section-title">
            <i class="bi bi-sticky me-2"></i>Notes
          </h6>
          <p class="section-content">{{ treatment.notes }}</p>
        </div>

        <div v-if="treatment.next_visit" class="alert alert-info mb-0">
          <i class="bi bi-info-circle me-2"></i>
          <strong>Next Visit:</strong> {{ formatDate(treatment.next_visit) }}
        </div>
      </div>
      <div class="card-footer">
        <button class="btn btn-sm btn-outline-primary" @click="$emit('print', treatment)">
          <i class="bi bi-printer me-1"></i>Print
        </button>
        <button class="btn btn-sm btn-outline-secondary ms-2" @click="$emit('share', treatment)">
          <i class="bi bi-share me-1"></i>Share
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'TreatmentCard',
  props: {
    treatment: {
      type: Object,
      required: true
    }
  },
  emits: ['print', 'share'],
  methods: {
    formatDate(date) {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }
  }
}
</script>

<style scoped>
.treatment-card {
  margin-bottom: 20px;
}

.treatment-card .card {
  border: 1px solid #e9ecef;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  transition: transform 0.2s, box-shadow 0.2s;
}

.treatment-card .card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.card-header {
  background-color: #f8f9fa;
  border-bottom: 2px solid #e9ecef;
}

.card-footer {
  background-color: #f8f9fa;
  border-top: 1px solid #e9ecef;
}

.treatment-section {
  padding: 10px;
  background-color: #f8f9fa;
  border-radius: 6px;
}

.section-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: #495057;
  margin-bottom: 8px;
}

.section-content {
  font-size: 0.9rem;
  color: #6c757d;
  margin-bottom: 0;
  white-space: pre-wrap;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>