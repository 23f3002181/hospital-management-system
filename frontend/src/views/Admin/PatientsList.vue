<template>
  <div class="patients-list">
    <div class="page-header mb-4">
      <div class="d-flex justify-content-between align-items-center">
        <div>
          <h2>Patients Management</h2>
          <p class="text-muted">Manage all patients in the system</p>
        </div>
      </div>
    </div>

    <!-- Search Bar -->
    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <div class="row">
          <div class="col-md-8">
            <input
              type="text"
              class="form-control"
              placeholder="Search by name, ID, phone, or email..."
              v-model="searchQuery"
              @input="handleSearch"
            />
          </div>
          <div class="col-md-4">
            <button class="btn btn-outline-primary w-100" @click="fetchPatients">
              <i class="bi bi-arrow-clockwise me-2"></i>Refresh
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Patients Table -->
    <div class="card shadow-sm">
      <div class="card-body">
        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-else-if="filteredPatients.length === 0" class="text-center py-5 text-muted">
          <i class="bi bi-inbox" style="font-size: 3rem;"></i>
          <p class="mt-3">No patients found</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Age/Gender</th>
                <th>Contact</th>
                <th>Email</th>
                <th>Registration Date</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="patient in filteredPatients" :key="patient.id">
                <td><strong>{{ patient.id }}</strong></td>
                <td>{{ patient.firstName }} {{ patient.lastName }}</td>
                <td>{{ patient.age }} yrs / {{ patient.gender }}</td>
                <td>{{ patient.phone }}</td>
                <td>{{ patient.email }}</td>
                <td>{{ formatDate(patient.registrationDate) }}</td>
                <td>
                  <span :class="patient.isActive ? 'badge bg-success' : 'badge bg-danger'">
                    {{ patient.isActive ? 'Active' : 'Inactive' }}
                  </span>
                </td>
                <td>
                  <button
                    class="btn btn-sm btn-outline-info me-2"
                    @click="viewPatientDetails(patient)"
                  >
                    <i class="bi bi-eye"></i>
                  </button>
                  <button
                    class="btn btn-sm btn-outline-primary me-2"
                    @click="showEditModal(patient)"
                  >
                    <i class="bi bi-pencil"></i>
                  </button>
                  <button
                    class="btn btn-sm btn-outline-danger"
                    @click="confirmDelete(patient)"
                  >
                    <i class="bi bi-trash"></i>
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>

    <!-- Patient Details Modal -->
    <div class="modal fade" id="patientDetailsModal" tabindex="-1" ref="detailsModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Patient Details</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <div class="modal-body">
            <div v-if="selectedPatient">
              <div class="row mb-3">
                <div class="col-md-6">
                  <h6 class="text-muted">Personal Information</h6>
                  <p><strong>Name:</strong> {{ selectedPatient.firstName }} {{ selectedPatient.lastName }}</p>
                  <p><strong>Age:</strong> {{ selectedPatient.age }} years</p>
                  <p><strong>Gender:</strong> {{ selectedPatient.gender }}</p>
                  <p><strong>Patient ID:</strong> {{ selectedPatient.id }}</p>
                </div>
                <div class="col-md-6">
                  <h6 class="text-muted">Contact Information</h6>
                  <p><strong>Phone:</strong> {{ selectedPatient.phone }}</p>
                  <p><strong>Email:</strong> {{ selectedPatient.email }}</p>
                  <p><strong>Address:</strong> {{ selectedPatient.address }}</p>
                </div>
              </div>
              <hr>
              <div class="row">
                <div class="col-12">
                  <h6 class="text-muted">Account Information</h6>
                  <p><strong>Username:</strong> {{ selectedPatient.username }}</p>
                  <p><strong>Registration Date:</strong> {{ formatDate(selectedPatient.registrationDate) }}</p>
                  <p><strong>Status:</strong>
                    <span :class="selectedPatient.isActive ? 'badge bg-success' : 'badge bg-danger'">
                      {{ selectedPatient.isActive ? 'Active' : 'Inactive' }}
                    </span>
                  </p>
                </div>
              </div>
            </div>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Edit Patient Modal -->
    <div class="modal fade" id="editPatientModal" tabindex="-1" ref="editModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Edit Patient Information</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <form @submit.prevent="handleUpdatePatient">
            <div class="modal-body">
              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">First Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="patientForm.firstName"
                    required
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Last Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="patientForm.lastName"
                    required
                  />
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Email</label>
                  <input
                    type="email"
                    class="form-control"
                    v-model="patientForm.email"
                    required
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Phone</label>
                  <input
                    type="tel"
                    class="form-control"
                    v-model="patientForm.phone"
                    required
                  />
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Age</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="patientForm.age"
                    required
                    min="1"
                    max="120"
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Gender</label>
                  <select class="form-select" v-model="patientForm.gender" required>
                    <option value="male">Male</option>
                    <option value="female">Female</option>
                    <option value="other">Other</option>
                  </select>
                </div>
              </div>

              <div class="mb-3">
                <label class="form-label">Address</label>
                <textarea
                  class="form-control"
                  v-model="patientForm.address"
                  rows="2"
                  required
                ></textarea>
              </div>

              <div class="mb-3 form-check">
                <input
                  type="checkbox"
                  class="form-check-input"
                  id="isActive"
                  v-model="patientForm.isActive"
                />
                <label class="form-check-label" for="isActive">
                  Active Status
                </label>
              </div>
            </div>
            <div class="modal-footer">
              <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">
                Cancel
              </button>
              <button type="submit" class="btn btn-primary" :disabled="submitting">
                <span v-if="submitting" class="spinner-border spinner-border-sm me-2"></span>
                Update Patient
              </button>
            </div>
          </form>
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
  name: 'PatientsList',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const submitting = ref(false)
    const searchQuery = ref('')
    const selectedPatient = ref(null)
    const detailsModalRef = ref(null)
    const editModalRef = ref(null)
    let detailsModal = null
    let editModal = null

    const patientForm = ref({
      id: null,
      firstName: '',
      lastName: '',
      email: '',
      phone: '',
      age: '',
      gender: '',
      address: '',
      isActive: true
    })

    const patients = computed(() => store.getters['admin/allPatients'])

    const filteredPatients = computed(() => {
      if (!searchQuery.value) {
        return patients.value
      }

      const query = searchQuery.value.toLowerCase()
      return patients.value.filter(p =>
        `${p.firstName} ${p.lastName}`.toLowerCase().includes(query) ||
        p.id.toString().includes(query) ||
        p.phone.includes(query) ||
        p.email.toLowerCase().includes(query)
      )
    })

    const fetchPatients = async () => {
      loading.value = true
      try {
        await store.dispatch('admin/fetchPatients')
      } catch (error) {
        console.error('Error fetching patients:', error)
      } finally {
        loading.value = false
      }
    }

    const viewPatientDetails = (patient) => {
      selectedPatient.value = patient
      detailsModal.show()
    }

    const showEditModal = (patient) => {
      patientForm.value = { ...patient }
      editModal.show()
    }

    const handleUpdatePatient = async () => {
      submitting.value = true
      try {
        // Call admin service to update patient
        await store.dispatch('admin/updatePatient', {
          id: patientForm.value.id,
          data: patientForm.value
        })
        editModal.hide()
        await fetchPatients()
        alert('Patient updated successfully!')
      } catch (error) {
        console.error('Error updating patient:', error)
        alert('Failed to update patient. Please try again.')
      } finally {
        submitting.value = false
      }
    }

    const confirmDelete = async (patient) => {
      if (confirm(`Are you sure you want to delete ${patient.firstName} ${patient.lastName}?`)) {
        try {
          await store.dispatch('admin/deletePatient', patient.id)
          await fetchPatients()
          alert('Patient deleted successfully')
        } catch (error) {
          console.error('Error deleting patient:', error)
          alert('Failed to delete patient. Please try again.')
        }
      }
    }

    const handleSearch = () => {
      // Search is reactive through computed property
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    onMounted(() => {
      fetchPatients()
      detailsModal = new Modal(detailsModalRef.value)
      editModal = new Modal(editModalRef.value)
    })

    return {
      loading,
      submitting,
      searchQuery,
      patients,
      filteredPatients,
      selectedPatient,
      patientForm,
      detailsModalRef,
      editModalRef,
      fetchPatients,
      viewPatientDetails,
      showEditModal,
      handleUpdatePatient,
      confirmDelete,
      handleSearch,
      formatDate
    }
  }
}
</script>

<style scoped>
.patients-list {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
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

.text-muted {
  color: #6c757d !important;
}
</style>