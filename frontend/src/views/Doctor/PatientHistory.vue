<template>
  <div class="patient-history">
    <div class="page-header mb-4">
      <button class="btn btn-outline-secondary mb-3" @click="goBack">
        <i class="bi bi-arrow-left me-2"></i>Back
      </button>
      <h2>Patient History</h2>
      <p class="text-muted" v-if="patient">{{ patient.firstName }} {{ patient.lastName }} - ID: {{ patient.id }}</p>
    </div>

    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else>
      <!-- Patient Information -->
      <div class="row mb-4">
        <div class="col-md-12">
          <div class="card shadow-sm">
            <div class="card-header bg-white">
              <h5 class="mb-0">Patient Information</h5>
            </div>
            <div class="card-body">
              <div class="row" v-if="patient">
                <div class="col-md-6">
                  <p><strong>Name:</strong> {{ patient.firstName }} {{ patient.lastName }}</p>
                  <p><strong>Age:</strong> {{ patient.age }} years</p>
                  <p><strong>Gender:</strong> {{ patient.gender }}</p>
                </div>
                <div class="col-md-6">
                  <p><strong>Email:</strong> {{ patient.email }}</p>
                  <p><strong>Phone:</strong> {{ patient.phone }}</p>
                  <p><strong>Address:</strong> {{ patient.address }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Treatment History -->
      <div class="row">
        <div class="col-12">
          <div class="card shadow-sm">
            <div class="card-header bg-white d-flex justify-content-between align-items-center">
              <h5 class="mb-0">Treatment History</h5>
              <span class="badge bg-primary">{{ treatments.length }} records</span>
            </div>
            <div class="card-body">
              <div v-if="treatments.length === 0" class="text-center py-5 text-muted">
<i class="bi bi-file-medical" style="font-size: 3rem;"></i>
<p class="mt-3">No treatment history available</p>
</div>
<div v-else>
            <div v-for="treatment in treatments" :key="treatment.id" class="treatment-card mb-3">
              <div class="d-flex justify-content-between align-items-start">
                <div class="flex-grow-1">
                  <div class="d-flex justify-content-between align-items-center mb-2">
                    <h6 class="mb-0">
                      <i class="bi bi-calendar3 me-2"></i>
                      {{ formatDate(treatment.visit_date) }}
                    </h6>
                    <span class="badge bg-success">Completed</span>
                  </div>

                  <div class="treatment-details">
                    <div class="mb-2">
                      <strong>Diagnosis:</strong>
                      <p class="mb-1 ms-3">{{ treatment.diagnosis }}</p>
                    </div>

                    <div class="mb-2">
                      <strong>Prescription:</strong>
                      <p class="mb-1 ms-3">{{ treatment.prescription }}</p>
                    </div>

                    <div v-if="treatment.notes" class="mb-2">
                      <strong>Notes:</strong>
                      <p class="mb-1 ms-3">{{ treatment.notes }}</p>
                    </div>

                    <div v-if="treatment.next_visit">
                      <strong>Next Visit:</strong>
                      <span class="ms-2 text-primary">{{ formatDate(treatment.next_visit) }}</span>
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
</div>
</div>
</template>
<script>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import doctorService from '@/services/doctor'

export default {
  name: 'PatientHistory',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const loading = ref(false)
    const patient = ref(null)
    const treatments = ref([])

    const patientId = route.params.id

    const fetchPatientHistory = async () => {
      loading.value = true
      try {
        const response = await doctorService.getPatientHistory(patientId)
        patient.value = response.patient
        treatments.value = response.treatments || []
      } catch (error) {
        console.error('Error fetching patient history:', error)
        alert('Failed to load patient history')
      } finally {
        loading.value = false
      }
    }

    const goBack = () => {
      router.back()
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    onMounted(() => {
      fetchPatientHistory()
    })

    return {
      loading,
      patient,
      treatments,
      goBack,
      formatDate
    }
  }
}
</script>
<style scoped>
.patient-history {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.treatment-card {
  padding: 20px;
  background-color: #f8f9fa;
  border-radius: 8px;
  border-left: 4px solid #28a745;
}

.treatment-card:hover {
  background-color: #e9ecef;
}

.treatment-details {
  margin-top: 15px;
  padding-left: 10px;
}

.treatment-details strong {
  color: #495057;
  font-size: 0.95rem;
}

.treatment-details p {
  color: #6c757d;
  white-space: pre-wrap;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>