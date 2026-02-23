<template>
  <div class="patient-history-card">
    <div class="card">
      <div class="card-header">
        <div class="d-flex justify-content-between align-items-center">
          <h5 class="mb-0">
            <i class="bi bi-person-circle me-2"></i>
            {{ patient.firstName }} {{ patient.lastName }}
          </h5>
          <span class="badge bg-primary">Patient ID: {{ patient.id }}</span>
        </div>
      </div>
      <div class="card-body">
        <div class="row mb-3">
          <div class="col-md-6">
            <div class="info-item">
              <strong>Age:</strong> {{ patient.age }} years
            </div>
            <div class="info-item">
              <strong>Gender:</strong> {{ patient.gender }}
            </div>
          </div>
          <div class="col-md-6">
            <div class="info-item">
              <strong>Phone:</strong> {{ patient.phone }}
            </div>
            <div class="info-item">
              <strong>Email:</strong> {{ patient.email }}
            </div>
          </div>
        </div>

        <div v-if="patient.blood_group" class="info-item">
          <strong>Blood Group:</strong> {{ patient.blood_group }}
        </div>

        <div v-if="patient.allergies" class="alert alert-warning mt-3">
          <strong><i class="bi bi-exclamation-triangle me-2"></i>Allergies:</strong>
          {{ patient.allergies }}
        </div>

        <div v-if="patient.medical_history" class="mt-3">
          <strong>Medical History:</strong>
          <p class="text-muted mb-0">{{ patient.medical_history }}</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'PatientHistoryCard',
  props: {
    patient: {
      type: Object,
      required: true
    }
  }
}
</script>

<style scoped>
.patient-history-card .card {
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.card-header {
  background-color: #f8f9fa;
  border-bottom: 2px solid #e9ecef;
}

.info-item {
  margin-bottom: 10px;
  font-size: 0.95rem;
}

.info-item strong {
  color: #495057;
  margin-right: 5px;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>