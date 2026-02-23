<template>
  <div class="auth-container">
    <div class="container">
      <div class="row justify-content-center">
        <div class="col-md-5">
          <div class="card shadow-lg">
            <div class="card-body p-5">
              <div class="text-center mb-4">
                <h2 class="text-primary fw-bold">Hospital Management System</h2>
                <p class="text-muted">Login to your account</p>
              </div>

              <form @submit.prevent="handleLogin">
                <div class="mb-3">
                  <label for="username" class="form-label">Username</label>
                  <input
                    type="text"
                    class="form-control"
                    id="username"
                    v-model="credentials.username"
                    required
                    placeholder="Enter your username"
                  />
                </div>

                <div class="mb-3">
                  <label for="password" class="form-label">Password</label>
                  <input
                    type="password"
                    class="form-control"
                    id="password"
                    v-model="credentials.password"
                    required
                    placeholder="Enter your password"
                  />
                </div>

                <div class="mb-3 form-check">
                  <input
                    type="checkbox"
                    class="form-check-input"
                    id="remember"
                    v-model="rememberMe"
                  />
                  <label class="form-check-label" for="remember">
                    Remember me
                  </label>
                </div>

                <div v-if="error" class="alert alert-danger" role="alert">
                  {{ error }}
                </div>

                <button
                  type="submit"
                  class="btn btn-primary w-100 py-2"
                  :disabled="loading"
                >
                  <span v-if="loading" class="spinner-border spinner-border-sm me-2"></span>
                  {{ loading ? 'Logging in...' : 'Login' }}
                </button>
              </form>

              <div class="text-center mt-4">
                <p class="mb-0">
                  Don't have an account?
                  <router-link to="/register" class="text-primary fw-bold">
                    Register here
                  </router-link>
                </p>
              </div>

              <div class="mt-3 text-center">
                <small class="text-muted">
                  Demo Accounts:<br>
                  Admin: admin/admin123<br>
                  Doctor: doctor1/doctor123<br>
                  Patient: patient1/patient123
                </small>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'

export default {
  name: 'Login',
  setup() {
    const store = useStore()
    const router = useRouter()

    const credentials = ref({
      username: '',
      password: ''
    })
    const rememberMe = ref(false)
    const loading = ref(false)
    const error = ref('')

    const handleLogin = async () => {
      loading.value = true
      error.value = ''

      try {
        const response = await store.dispatch('auth/login', credentials.value)
        
        // Redirect based on role
        const role = response.user.role
        if (role === 'admin') {
          router.push('/admin/dashboard')
        } else if (role === 'doctor') {
          router.push('/doctor/dashboard')
        } else if (role === 'patient') {
          router.push('/patient/dashboard')
        }
      } catch (err) {
        error.value = err.response?.data?.message || 'Login failed. Please check your credentials.'
      } finally {
        loading.value = false
      }
    }

    return {
      credentials,
      rememberMe,
      loading,
      error,
      handleLogin
    }
  }
}
</script>

<style scoped>
.auth-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
}

.card {
  border-radius: 15px;
  border: none;
}

.text-primary {
  color: #667eea !important;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border: none;
  font-weight: 600;
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

.form-control:focus {
  border-color: #667eea;
  box-shadow: 0 0 0 0.2rem rgba(102, 126, 234, 0.25);
}
</style>