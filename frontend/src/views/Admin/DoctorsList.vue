<template>
  <div class="doctors-list">
    <div class="page-header mb-4">
      <div class="d-flex justify-content-between align-items-center">
        <div>
          <h2>Doctors Management</h2>
          <p class="text-muted">Manage all doctors in the system</p>
        </div>
        <button class="btn btn-primary" @click="showAddModal">
          <i class="bi bi-plus-circle me-2"></i>Add Doctor
        </button>
      </div>
    </div>

    <!-- Search Bar -->
    <div class="card shadow-sm mb-4">
      <div class="card-body">
        <div class="row">
          <div class="col-md-6">
            <input
              type="text"
              class="form-control"
              placeholder="Search by name or specialization..."
              v-model="searchQuery"
              @input="handleSearch"
            />
          </div>
          <div class="col-md-3">
            <select class="form-select" v-model="filterSpecialization">
              <option value="">All Specializations</option>
              <option v-for="spec in specializations" :key="spec" :value="spec">
                {{ spec }}
              </option>
            </select>
          </div>
        </div>
      </div>
    </div>

    <!-- Doctors Table -->
    <div class="card shadow-sm">
      <div class="card-body">
        <div v-if="loading" class="text-center py-5">
          <div class="spinner-border text-primary" role="status">
            <span class="visually-hidden">Loading...</span>
          </div>
        </div>

        <div v-else-if="filteredDoctors.length === 0" class="text-center py-5 text-muted">
          <i class="bi bi-inbox" style="font-size: 3rem;"></i>
          <p class="mt-3">No doctors found</p>
        </div>

        <div v-else class="table-responsive">
          <table class="table table-hover">
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Specialization</th>
                <th>Email</th>
                <th>Phone</th>
                <th>Experience</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="doctor in filteredDoctors" :key="doctor.id">
                <td>{{ doctor.id }}</td>
                <td>
                  <strong>Dr. {{ doctor.firstName }} {{ doctor.lastName }}</strong>
                </td>
                <td>
                  <span class="badge bg-info">{{ doctor.specialization }}</span>
                </td>
                <td>{{ doctor.email }}</td>
                <td>{{ doctor.phone }}</td>
                <td>{{ doctor.experience }} years</td>
                <td>
                  <span :class="doctor.isActive ? 'badge bg-success' : 'badge bg-danger'">
                    {{ doctor.isActive ? 'Active' : 'Inactive' }}
                  </span>
                </td>
                <td>
                  <button
                    class="btn btn-sm btn-outline-primary me-2"
                    @click="showEditModal(doctor)"
                  >
                    <i class="bi bi-pencil"></i>
                  </button>
                  <button
                    class="btn btn-sm btn-outline-danger"
                    @click="confirmDelete(doctor)"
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

    <!-- Add/Edit Doctor Modal -->
    <div class="modal fade" id="doctorModal" tabindex="-1" ref="doctorModalRef">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">{{ isEditMode ? 'Edit Doctor' : 'Add Doctor' }}</h5>
            <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
          </div>
          <form @submit.prevent="handleSubmit">
            <div class="modal-body">
              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">First Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="doctorForm.firstName"
                    required
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Last Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="doctorForm.lastName"
                    required
                  />
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Username</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="doctorForm.username"
                    required
                    :disabled="isEditMode"
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Email</label>
                  <input
                    type="email"
                    class="form-control"
                    v-model="doctorForm.email"
                    required
                  />
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Phone</label>
                  <input
                    type="tel"
                    class="form-control"
                    v-model="doctorForm.phone"
                    required
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Specialization</label>
                  <select class="form-select" v-model="doctorForm.specialization" required>
                    <option value="">Select Specialization</option>
                    <option value="Cardiology">Cardiology</option>
                    <option value="Dermatology">Dermatology</option>
                    <option value="Neurology">Neurology</option>
                    <option value="Orthopedics">Orthopedics</option>
                    <option value="Pediatrics">Pediatrics</option>
                    <option value="Psychiatry">Psychiatry</option>
                    <option value="General Medicine">General Medicine</option>
                  </select>
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Experience (years)</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="doctorForm.experience"
                    required
                    min="0"
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">Qualification</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="doctorForm.qualification"
                    required
                  />
                </div>
              </div>

              <div class="mb-3" v-if="!isEditMode">
                <label class="form-label">Password</label>
                <input
                  type="password"
                  class="form-control"
                  v-model="doctorForm.password"
                  required
                  minlength="6"
                />
              </div>

              <div class="mb-3 form-check">
                <input
                  type="checkbox"
                  class="form-check-input"
                  id="isActive"
                  v-model="doctorForm.isActive"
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
                {{ isEditMode ? 'Update' : 'Add' }} Doctor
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
  name: 'DoctorsList',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const submitting = ref(false)
    const searchQuery = ref('')
    const filterSpecialization = ref('')
    const isEditMode = ref(false)
    const doctorModalRef = ref(null)
    let doctorModal = null

    const doctorForm = ref({
      id: null,
      firstName: '',
      lastName: '',
      username: '',
      email: '',
      phone: '',
      specialization: '',
      experience: '',
      qualification: '',
      password: '',
      isActive: true
      })

    const doctors = computed(() => store.getters['admin/allDoctors'])

const specializations = computed(() => {
  return [...new Set(doctors.value.map(d => d.specialization))]
})

const filteredDoctors = computed(() => {
  let filtered = doctors.value

  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    filtered = filtered.filter(d =>
      `${d.firstName} ${d.lastName}`.toLowerCase().includes(query) ||
      d.specialization.toLowerCase().includes(query)
    )
  }

  if (filterSpecialization.value) {
    filtered = filtered.filter(d => d.specialization === filterSpecialization.value)
  }

  return filtered
})

const fetchDoctors = async () => {
  loading.value = true
  try {
    await store.dispatch('admin/fetchDoctors')
  } catch (error) {
    console.error('Error fetching doctors:', error)
  } finally {
    loading.value = false
  }
}

const showAddModal = () => {
  isEditMode.value = false
  resetForm()
  doctorModal.show()
}

const showEditModal = (doctor) => {
  isEditMode.value = true
  doctorForm.value = { ...doctor }
  doctorModal.show()
}

const handleSubmit = async () => {
  submitting.value = true
  try {
    if (isEditMode.value) {
      await store.dispatch('admin/updateDoctor', {
        id: doctorForm.value.id,
        data: doctorForm.value
      })
    } else {
      await store.dispatch('admin/addDoctor', doctorForm.value)
    }
    doctorModal.hide()
    await fetchDoctors()
  } catch (error) {
    console.error('Error saving doctor:', error)
    alert('Failed to save doctor. Please try again.')
  } finally {
    submitting.value = false
  }
}

const confirmDelete = async (doctor) => {
  if (confirm(`Are you sure you want to delete Dr. ${doctor.firstName} ${doctor.lastName}?`)) {
    try {
      await store.dispatch('admin/deleteDoctor', doctor.id)
      await fetchDoctors()
    } catch (error) {
      console.error('Error deleting doctor:', error)
      alert('Failed to delete doctor. Please try again.')
    }
  }
}

const resetForm = () => {
  doctorForm.value = {
    id: null,
    firstName: '',
    lastName: '',
    username: '',
    email: '',
    phone: '',
    specialization: '',
    experience: '',
    qualification: '',
    password: '',
    isActive: true
  }
}

const handleSearch = () => {
  // Search is reactive through computed property
}

onMounted(() => {
  fetchDoctors()
  doctorModal = new Modal(doctorModalRef.value)
})

return {
  loading,
  submitting,
  searchQuery,
  filterSpecialization,
  isEditMode,
  doctorForm,
  doctors,
  filteredDoctors,
  specializations,
  doctorModalRef,
  showAddModal,
  showEditModal,
  handleSubmit,
  confirmDelete,
  handleSearch
}
}
}
</script>
<style scoped>
.doctors-list {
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
}
</style>