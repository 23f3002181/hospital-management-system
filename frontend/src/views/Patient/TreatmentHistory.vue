<template>
  <div class="treatment-history">
    <div class="page-header mb-4">
      <div class="d-flex justify-content-between align-items-center">
        <div>
          <h2>Treatment History</h2>
          <p class="text-muted">View your complete medical history</p>
        </div>
        <button class="btn btn-primary" @click="exportHistory" :disabled="exporting">
          <span v-if="exporting" class="spinner-border spinner-border-sm me-2"></span>
          <i v-else class="bi bi-download me-2"></i>
          Export as CSV
        </button>
      </div>
    </div>

    <!-- Statistics Cards -->
    <div class="row mb-4">
      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Total Visits</h6>
            <h3 class="mb-0">{{ treatmentHistory.length }}</h3>
          </div>
        </div>
      </div>

      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Last Visit</h6>
            <h3 class="mb-0">{{ lastVisitDate }}</h3>
          </div>
        </div>
      </div>

      <div class="col-md-4 mb-3">
        <div class="stat-card card border-0 shadow-sm">
          <div class="card-body">
            <h6 class="text-muted mb-2">Doctors Consulted</h6>
            <h3 class="mb-0">{{ uniqueDoctorsCount }}</h3>
          </div>
        </div>
      </div>
    </div>

    <!-- Search and Filter -->
    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <div class="row">
          <div class="col-md-6">
            <input
              type="text"
              class="form-control"
              placeholder="Search by doctor name, diagnosis, or treatment..."
              v-model="searchQuery"
            />
          </div>
          <div class="col-md-3">
            <select class="form-select" v-model="filterYear">
              <option value="">All Years</option>
              <option v-for="year in availableYears" :key="year" :value="year">
                {{ year }}
              </option>
            </select>
          </div>
          <div class="col-md-3">
            <button class="btn btn-outline-secondary w-100" @click="clearFilters">
              <i class="bi bi-x-circle me-2"></i>Clear Filters
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Treatment History List -->
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="filteredHistory.length === 0" class="card shadow-sm">
      <div class="card-body text-center py-5 text-muted">
        <i class="bi bi-file-medical" style="font-size: 3rem;"></i>
        <p class="mt-3">No treatment history found</p>
      </div>
    </div>

    <div v-else>
      <div v-for="treatment in filteredHistory" :key="treatment.id" class="card shadow-sm mb-3">
        <div class="card-body">
          <div class="d-flex justify-content-between align-items-start mb-3">
            <div>
              <h5 class="mb-1">
                <i class="bi bi-calendar3 me-2 text-primary"></i>
                {{ formatDate(treatment.visit_date) }}
              </h5>
              <p class="text-muted mb-0">
                <i class="bi bi-person-badge me-2"></i>
                Dr. {{ treatment.doctor_name }} - {{ treatment.specialization }}
              </p>
            </div>
            <span class="badge bg-success">Completed</span>
          </div>

          <div class="treatment-details">
            <div class="row mb-3">
              <div class="col-md-6">
                <div class="detail-section">
                  <h6 class="text-muted mb-2">
                    <i class="bi bi-clipboard-pulse me-2"></i>Diagnosis
                  </h6>
                  <p class="ms-4">{{ treatment.diagnosis }}</p>
                </div>
              </div>
              <div class="col-md-6">
                <div class="detail-section">
                  <h6 class="text-muted mb-2">
                    <i class="bi bi-capsule me-2"></i>Prescription
                  </h6>
                  <p class="ms-4">{{ treatment.prescription }}</p>
                </div>
              </div>
            </div>

            <div v-if="treatment.notes" class="row mb-3">
              <div class="col-12">
                <div class="detail-section">
                  <h6 class="text-muted mb-2">
                    <i class="bi bi-sticky me-2"></i>Notes
                  </h6>
                  <p class="ms-4">{{ treatment.notes }}</p>
                </div>
              </div>
            </div>

            <div v-if="treatment.next_visit" class="alert alert-info mb-0">
              <i class="bi bi-info-circle me-2"></i>
              <strong>Next Visit Recommended:</strong> {{ formatDate(treatment.next_visit) }}
            </div>
          </div>

          <div class="mt-3">
            <button class="btn btn-sm btn-outline-primary" @click="printTreatment(treatment)">
              <i class="bi bi-printer me-1"></i>Print
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Export Status Modal -->
    <div class="modal fade" id="exportModal" tabindex="-1" ref="exportModalRef">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Export Status</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body text-center py-4">
            <div v-if="exportStatus === 'processing'">
              <div class="spinner-border text-primary mb-3" role="status"></div>
              <p>Preparing your treatment history export...</p>
              <p class="text-muted small">This may take a few moments</p>
            </div>
            <div v-else-if="exportStatus === 'completed'">
              <i class="bi bi-check-circle text-success" style="font-size: 3rem;"></i>
              <p class="mt-3">Export completed successfully!</p>
              <button class="btn btn-primary mt-2" @click="downloadExport">
                <i class="bi bi-download me-2"></i>Download CSV
              </button>
            </div>
            <div v-else-if="exportStatus === 'failed'">
              <i class="bi bi-x-circle text-danger" style="font-size: 3rem;"></i>
              <p class="mt-3">Export failed. Please try again.</p>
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
import { Modal } from 'bootstrap'

export default {
  name: 'TreatmentHistory',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const exporting = ref(false)
    const searchQuery = ref('')
    const filterYear = ref('')
    const exportStatus = ref('')
    const exportTaskId = ref(null)
    const exportModalRef = ref(null)
    let exportModal = null

    const treatmentHistory = computed(() => store.getters['patient/myTreatmentHistory'])

    const filteredHistory = computed(() => {
      let filtered = treatmentHistory.value

      // Search filter
      if (searchQuery.value) {
        const query = searchQuery.value.toLowerCase()
        filtered = filtered.filter(t =>
          t.doctor_name.toLowerCase().includes(query) ||
          t.diagnosis.toLowerCase().includes(query) ||
          t.prescription.toLowerCase().includes(query)
        )
      }

      // Year filter
      if (filterYear.value) {
        filtered = filtered.filter(t => {
          const year = new Date(t.visit_date).getFullYear()
          return year === parseInt(filterYear.value)
        })
      }

      return filtered.sort((a, b) => new Date(b.visit_date) - new Date(a.visit_date))
    })

    const availableYears = computed(() => {
      const years = treatmentHistory.value.map(t => new Date(t.visit_date).getFullYear())
      return [...new Set(years)].sort((a, b) => b - a)
    })

    const lastVisitDate = computed(() => {
      if (treatmentHistory.value.length === 0) return 'N/A'
      const sorted = [...treatmentHistory.value].sort((a, b) => 
        new Date(b.visit_date) - new Date(a.visit_date)
      )
      return formatDate(sorted[0].visit_date)
    })

    const uniqueDoctorsCount = computed(() => {
      const doctors = treatmentHistory.value.map(t => t.doctor_id)
      return new Set(doctors).size
    })

    const fetchTreatmentHistory = async () => {
      loading.value = true
      try {
        await store.dispatch('patient/fetchTreatmentHistory')
      } catch (error) {
        console.error('Error fetching treatment history:', error)
      } finally {
        loading.value = false
      }
    }

    const exportHistory = async () => {
      exporting.value = true
      exportStatus.value = 'processing'
      exportModal.show()

      try {
        const response = await store.dispatch('patient/exportTreatmentHistory')
        exportTaskId.value = response.task_id

        // Poll for export completion
        checkExportStatus()
      } catch (error) {
        console.error('Error exporting history:', error)
        exportStatus.value = 'failed'
      } finally {
        exporting.value = false
      }
    }

    const checkExportStatus = async () => {
      const interval = setInterval(async () => {
        try {
          const response = await store.dispatch('patient/checkExportStatus', exportTaskId.value)
          
          if (response.status === 'completed') {
            exportStatus.value = 'completed'
            clearInterval(interval)
          } else if (response.status === 'failed') {
            exportStatus.value = 'failed'
            clearInterval(interval)
          }
        } catch (error) {
          console.error('Error checking export status:', error)
          exportStatus.value = 'failed'
          clearInterval(interval)
        }
      }, 2000) // Check every 2 seconds
    }

    const downloadExport = () => {
      // Trigger download
      const downloadUrl = `/api/patient/download-export/${exportTaskId.value}`
      window.open(downloadUrl, '_blank')
      exportModal.hide()
    }

    const printTreatment = (treatment) => {
      // Create a printable version
      const printWindow = window.open('', '', 'height=600,width=800')
      printWindow.document.write(`
        <html>
          <head>
            <title>Treatment Record</title>
            <style>
              body { font-family: Arial, sans-serif; padding: 20px; }
              h2 { color: #0d6efd; }
              .section { margin: 20px 0; }
              .label { font-weight: bold; color: #6c757d; }
            </style>
          </head>
          <body>
            <h2>Treatment Record</h2>
            <div class="section">
              <p class="label">Date:</p>
              <p>${formatDate(treatment.visit_date)}</p>
            </div>
            <div class="section">
              <p class="label">Doctor:</p>
              <p>Dr. ${treatment.doctor_name} - ${treatment.specialization}</p>
            </div>
            <div class="section">
              <p class="label">Diagnosis:</p>
              <p>${treatment.diagnosis}</p>
            </div>
            <div class="section">
              <p class="label">Prescription:</p>
              <p>${treatment.prescription}</p>
            </div>
            ${treatment.notes ? `
              <div class="section">
                <p class="label">Notes:</p>
                <p>${treatment.notes}</p>
              </div>
            ` : ''}
          </body>
        </html>
      `)
      printWindow.document.close()
      printWindow.print()
    }

    const clearFilters = () => {
      searchQuery.value = ''
      filterYear.value = ''
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    onMounted(() => {
      fetchTreatmentHistory()
      exportModal = new Modal(exportModalRef.value)
    })

    return {
      loading,
      exporting,
      searchQuery,
      filterYear,
      treatmentHistory,
      filteredHistory,
      availableYears,
      lastVisitDate,
      uniqueDoctorsCount,
      exportStatus,
      exportModalRef,
      exportHistory,
      downloadExport,
      printTreatment,
      clearFilters,
      formatDate
    }
  }
}
</script>

<style scoped>
.treatment-history {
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

.treatment-details {
  background-color: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
  margin-top: 15px;
}

.detail-section h6 {
  font-size: 0.9rem;
  font-weight: 600;
}

.detail-section p {
  color: #495057;
  white-space: pre-wrap;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>