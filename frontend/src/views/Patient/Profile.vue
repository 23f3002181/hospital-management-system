<template>
  <div class="patient-profile">
    <div class="page-header mb-4">
      <h2>My Profile</h2>
      <p class="text-muted">View and update your personal information</p>
    </div>

    <div class="row">
      <!-- Profile Information -->
      <div class="col-md-8 mb-4">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Personal Information</h5>
          </div>
          <div class="card-body">
            <form @submit.prevent="updateProfile">
              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label">First Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.firstName"
                    required
                    :disabled="!editing"
                  />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Last Name</label>
                  <input
                    type="text"
                    class="form-control"
                    v-model="profileForm.lastName"
                    required
                    :disabled="!editing"
                  />
                </div>
              </div>

              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label">Email</label>
                  <input
                    type="email"
                    class="form-control"
                    v-model="profileForm.email"
                    required
                    :disabled="!editing"
                  />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Phone Number</label>
                  <input
                    type="tel"
                    class="form-control"
                    v-model="profileForm.phone"
                    required
                    :disabled="!editing"
                  />
                </div>
              </div>

              <div class="row mb-3">
                <div class="col-md-6">
                  <label class="form-label">Age</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="profileForm.age"
                    required
                    min="1"
                    max="120"
                    :disabled="!editing"
                  />
                </div>
                <div class="col-md-6">
                  <label class="form-label">Gender</label>
                  <select
                    class="form-select"
                    v-model="profileForm.gender"
                    required
                    :disabled="!editing"
                  >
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
                  v-model="profileForm.address"
                  rows="3"
                  required
                  :disabled="!editing"
                ></textarea>
              </div>

              <div v-if="error" class="alert alert-danger">
                {{ error }}
              </div>

              <div v-if="success" class="alert alert-success">
                {{ success }}
              </div>

              <div class="d-flex gap-2">
                <button
                  v-if="!editing"
                  type="button"
                  class="btn btn-primary"
                  @click="editing = true"
>
<i class="bi bi-pencil me-2"></i>Edit Profile
</button>
<template v-else>
<button
                 type="submit"
                 class="btn btn-success"
                 :disabled="submitting"
               >
<span v-if="submitting" class="spinner-border spinner-border-sm me-2"></span>
<i v-else class="bi bi-check-circle me-2"></i>
Save Changes
</button>
<button
type="button"
class="btn btn-secondary"
@click="cancelEdit"
>
<i class="bi bi-x-circle me-2"></i>Cancel
</button>
</template>
</div>
</form>
</div>
</div>
</div>
<!-- Profile Summary -->
  <div class="col-md-4">
    <div class="card shadow-sm mb-4">
      <div class="card-body text-center">
        <div class="profile-avatar mb-3">
          <i class="bi bi-person-circle"></i>
        </div>
        <h5>{{ currentUser.firstName }} {{ currentUser.lastName }}</h5>
        <p class="text-muted mb-2">Patient ID: {{ currentUser.id }}</p>
        <p class="text-muted small">Member since {{ formatDate(currentUser.registrationDate) }}</p>
      </div>
    </div>

    <div class="card shadow-sm">
      <div class="card-header bg-white">
        <h6 class="mb-0">Account Settings</h6>
      </div>
      <div class="card-body">
        <div class="d-grid gap-2">
          <button
            class="btn btn-outline-primary"
            @click="showChangePasswordModal"
          >
            <i class="bi bi-key me-2"></i>Change Password
          </button>
          <button
            class="btn btn-outline-danger"
            @click="deleteAccount"
          >
            <i class="bi bi-trash me-2"></i>Delete Account
          </button>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- Change Password Modal -->
<div class="modal fade" id="passwordModal" tabindex="-1" ref="passwordModalRef">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h5 class="modal-title">Change Password</h5>
        <button type="button" class="btn-close" data-bs-dismiss="modal"></button>
      </div>
      <form @submit.prevent="changePassword">
        <div class="modal-body">
          <div class="mb-3">
            <label class="form-label">Current Password</label>
            <input
              type="password"
              class="form-control"
              v-model="passwordForm.currentPassword"
              required
            />
          </div>
          <div class="mb-3">
            <label class="form-label">New Password</label>
            <input
              type="password"
              class="form-control"
              v-model="passwordForm.newPassword"
              required
              minlength="6"
            />
          </div>
          <div class="mb-3">
            <label class="form-label">Confirm New Password</label>
            <input
              type="password"
              class="form-control"
              v-model="passwordForm.confirmPassword"
              required
            />
            <small v-if="passwordMismatch" class="text-danger">
              Passwords do not match
            </small>
          </div>

          <div v-if="passwordError" class="alert alert-danger">
            {{ passwordError }}
          </div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">
            Cancel
          </button>
          <button
            type="submit"
            class="btn btn-primary"
            :disabled="passwordMismatch || changingPassword"
          >
            <span v-if="changingPassword" class="spinner-border spinner-border-sm me-2"></span>
            Change Password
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
import { useRouter } from 'vue-router'
import { Modal } from 'bootstrap'

export default {
  name: 'Profile',
  setup() {
    const store = useStore()
    const router = useRouter()
    const editing = ref(false)
    const submitting = ref(false)
    const changingPassword = ref(false)
    const error = ref('')
    const success = ref('')
    const passwordError = ref('')
    const passwordModalRef = ref(null)
    let passwordModal = null

    const currentUser = computed(() => store.getters['auth/currentUser'])
    const currentPatient = computed(() => store.getters['patient/currentPatientData'])

    const profileForm = ref({
      firstName: '',
      lastName: '',
      email: '',
      phone: '',
      age: '',
      gender: '',
      address: ''
    })

    const passwordForm = ref({
      currentPassword: '',
      newPassword: '',
      confirmPassword: ''
    })

    const passwordMismatch = computed(() => {
      return passwordForm.value.newPassword !== passwordForm.value.confirmPassword &&
             passwordForm.value.confirmPassword !== ''
    })

    const loadProfile = () => {
      profileForm.value = {
        firstName: currentUser.value.firstName,
        lastName: currentUser.value.lastName,
        email: currentUser.value.email,
        phone: currentUser.value.phone,
        age: currentUser.value.age,
        gender: currentUser.value.gender,
        address: currentUser.value.address
      }
    }

    const updateProfile = async () => {
      submitting.value = true
      error.value = ''
      success.value = ''

      try {
        await patientService.updateProfile(profileForm.value)
        // Update user in store
        store.commit('auth/SET_USER', {
          ...currentUser.value,
          ...profileForm.value
        })
        success.value = 'Profile updated successfully!'
        editing.value = false
      } catch (err) {
        error.value = err.response?.data?.message || 'Failed to update profile'
      } finally {
        submitting.value = false
      }
    }

    const cancelEdit = () => {
      loadProfile()
      editing.value = false
      error.value = ''
      success.value = ''
    }

    const showChangePasswordModal = () => {
      passwordForm.value = {
        currentPassword: '',
        newPassword: '',
        confirmPassword: ''
      }
      passwordError.value = ''
      passwordModal.show()
    }

    const changePassword = async () => {
      if (passwordMismatch.value) {
        passwordError.value = 'Passwords do not match'
        return
      }

      changingPassword.value = true
      passwordError.value = ''

      try {
        // Call API to change password
        await patientService.changePassword({
          currentPassword: passwordForm.value.currentPassword,
          newPassword: passwordForm.value.newPassword
        })
        passwordModal.hide()
        alert('Password changed successfully!')
      } catch (err) {
        passwordError.value = err.response?.data?.message || 'Failed to change password'
      } finally {
        changingPassword.value = false
      }
    }

    const deleteAccount = async () => {
      if (confirm('Are you sure you want to delete your account? This action cannot be undone.')) {
        if (confirm('Please confirm again. All your data will be permanently deleted.')) {
          try {
            // Call API to delete account
            await patientService.deleteAccount()
            store.dispatch('auth/logout')
            router.push('/login')
            alert('Account deleted successfully')
          } catch (error) {
            console.error('Error deleting account:', error)
            alert('Failed to delete account. Please try again.')
          }
        }
      }
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long'
      })
    }

    onMounted(() => {
      loadProfile()
      passwordModal = new Modal(passwordModalRef.value)
    })

    return {
      currentUser,
      currentPatient,
      editing,
      submitting,
      changingPassword,
      error,
      success,
      passwordError,
      profileForm,
      passwordForm,
      passwordMismatch,
      passwordModalRef,
      updateProfile,
      cancelEdit,
      showChangePasswordModal,
      changePassword,
      deleteAccount,
      formatDate
    }
  }
}
</script>
<style scoped>
.patient-profile {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.profile-avatar {
  font-size: 5rem;
  color: #6c757d;
}

.form-control:disabled,
.form-select:disabled {
  background-color: #f8f9fa;
  cursor: not-allowed;
}
</style>