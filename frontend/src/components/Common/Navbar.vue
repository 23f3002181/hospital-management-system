<template>
  <nav class="navbar navbar-expand-lg navbar-light shadow-sm " style="background-color: #e0e0e0;">
    <div class="container-fluid">
      <router-link class="navbar-brand fw-bold" to="/">
        <i class="bi bi-hospital me-2"></i>
        Hospital Management System
      </router-link>

      <button
        class="navbar-toggler"
        type="button"
        @click="toggleMobileMenu"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" :class="{ show: showMobileMenu }" id="navbarNav">
        <ul class="navbar-nav ms-auto align-items-lg-center">
          <!-- Admin Navigation -->
          <template v-if="userRole === 'admin'">
            <li class="nav-item">
              <router-link class="nav-link" to="/admin/dashboard">
                <i class="bi bi-speedometer2 me-1"></i>Dashboard
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/admin/doctors">
                <i class="bi bi-person-badge me-1"></i>Doctors
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/admin/patients">
                <i class="bi bi-people me-1"></i>Patients
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/admin/appointments">
                <i class="bi bi-calendar-check me-1"></i>Appointments
              </router-link>
            </li>
          </template>

          <!-- Doctor Navigation -->
          <template v-if="userRole === 'doctor'">
            <li class="nav-item">
              <router-link class="nav-link" to="/doctor/dashboard">
                <i class="bi bi-speedometer2 me-1"></i>Dashboard
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/doctor/appointments">
                <i class="bi bi-calendar-check me-1"></i>Appointments
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/doctor/availability">
                <i class="bi bi-clock me-1"></i>Availability
              </router-link>
            </li>
          </template>

          <!-- Patient Navigation -->
          <template v-if="userRole === 'patient'">
            <li class="nav-item">
              <router-link class="nav-link" to="/patient/dashboard">
                <i class="bi bi-speedometer2 me-1"></i>Dashboard
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/patient/book-appointment">
                <i class="bi bi-calendar-plus me-1"></i>Book Appointment
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/patient/appointments">
                <i class="bi bi-calendar-check me-1"></i>My Appointments
              </router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/patient/history">
                <i class="bi bi-file-medical me-1"></i>History
              </router-link>
            </li>
          </template>

          <!-- User Dropdown -->
          <li class="nav-item dropdown ms-lg-3" ref="dropdownRef">
            <a
              class="nav-link dropdown-toggle d-flex align-items-center"
              href="#"
              @click.prevent="toggleDropdown"
              role="button"
              aria-expanded="false"
            >
              <i class="bi bi-person-circle me-2" style="font-size: 1.5rem;"></i>
              <span>{{ currentUser.firstName }}</span>
            </a>
            <ul class="dropdown-menu dropdown-menu-end" :class="{ show: showDropdown }">
              <li>
                <div class="dropdown-header">
                  <strong>{{ currentUser.username }}</strong>
                  <br>
                  <small class="text-muted text-capitalize">{{ userRole }}</small>
                </div>
              </li>
              <li><hr class="dropdown-divider"></li>
              <li v-if="userRole === 'patient'">
                <router-link class="dropdown-item" to="/patient/profile" @click="closeDropdown">
                  <i class="bi bi-person me-2"></i>My Profile
                </router-link>
              </li>
              <li>
                <a class="dropdown-item text-danger" href="#" @click.prevent="confirmLogout">
                  <i class="bi bi-box-arrow-right me-2"></i>Logout
                </a>
              </li>
            </ul>
          </li>
        </ul>
      </div>
    </div>

    <!-- Logout Confirmation Modal -->
    <div class="modal fade" :class="{ show: showLogoutModal }" :style="{ display: showLogoutModal ? 'block' : 'none' }" tabindex="-1">
      <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Confirm Logout</h5>
            <button type="button" class="btn-close" @click="closeLogoutModal"></button>
          </div>
          <div class="modal-body">
            <p>Are you sure you want to logout?</p>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" @click="closeLogoutModal">
              Cancel
            </button>
            <button type="button" class="btn btn-danger" @click="handleLogout" :disabled="loggingOut">
              <span v-if="loggingOut" class="spinner-border spinner-border-sm me-2"></span>
              {{ loggingOut ? 'Logging out...' : 'Logout' }}
            </button>
          </div>
        </div>
      </div>
    </div>
    <div v-if="showLogoutModal" class="modal-backdrop fade show"></div>
  </nav>
</template>

<script>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useStore } from 'vuex'
import { useRouter } from 'vue-router'

export default {
  name: 'Navbar',
  setup() {
    const store = useStore()
    const router = useRouter()
    const loggingOut = ref(false)
    const showDropdown = ref(false)
    const showMobileMenu = ref(false)
    const showLogoutModal = ref(false)
    const dropdownRef = ref(null)

    const currentUser = computed(() => store.getters['auth/currentUser'])
    const userRole = computed(() => store.getters['auth/userRole'])

    const toggleDropdown = () => {
      showDropdown.value = !showDropdown.value
    }

    const closeDropdown = () => {
      showDropdown.value = false
    }

    const toggleMobileMenu = () => {
      showMobileMenu.value = !showMobileMenu.value
    }

    const confirmLogout = () => {
      closeDropdown()
      showLogoutModal.value = true
    }

    const closeLogoutModal = () => {
      showLogoutModal.value = false
    }

    const handleLogout = async () => {
      loggingOut.value = true
      try {
        await store.dispatch('auth/logout')
        showLogoutModal.value = false
        router.push('/login')
      } catch (error) {
        console.error('Logout error:', error)
        alert('Logout failed. Please try again.')
      } finally {
        loggingOut.value = false
      }
    }

    // Close dropdown when clicking outside
    const handleClickOutside = (event) => {
      if (dropdownRef.value && !dropdownRef.value.contains(event.target)) {
        showDropdown.value = false
      }
    }

    onMounted(() => {
      document.addEventListener('click', handleClickOutside)
    })

    onUnmounted(() => {
      document.removeEventListener('click', handleClickOutside)
    })

    return {
      currentUser,
      userRole,
      loggingOut,
      showDropdown,
      showMobileMenu,
      showLogoutModal,
      dropdownRef,
      toggleDropdown,
      closeDropdown,
      toggleMobileMenu,
      confirmLogout,
      closeLogoutModal,
      handleLogout
    }
  }
}
</script>

<style scoped>
.navbar {
  padding: 1rem 0;
}

.navbar-brand {
  font-size: 1.3rem;
  display: flex;
  align-items: center;
}

.navbar-brand i {
  font-size: 1.5rem;
}

.nav-link {
  padding: 0.5rem 1rem;
  border-radius: 5px;
  transition: background-color 0.3s;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.nav-link:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.nav-link.router-link-active {
  background-color: rgba(255, 255, 255, 0.2);
  font-weight: 600;
}

.dropdown {
  position: relative;
}

.dropdown-menu {
  min-width: 200px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  position: absolute;
  top: 100%;
  right: 0;
  z-index: 1000;
  display: none;
}

.dropdown-menu.show {
  display: block;
}

.dropdown-header {
  padding: 0.75rem 1rem;
}

.dropdown-item {
  padding: 0.5rem 1rem;
  display: flex;
  align-items: center;
  cursor: pointer;
}

.dropdown-item:hover {
  background-color: #f8f9fa;
}

.dropdown-item.text-danger:hover {
  background-color: #fff5f5;
  color: #dc3545 !important;
}

.dropdown-item i {
  width: 20px;
}

.modal {
  background-color: rgba(0, 0, 0, 0.5);
}

.modal.show {
  display: block !important;
}

.modal-backdrop {
  position: fixed;
  top: 0;
  left: 0;
  z-index: 1040;
  width: 100vw;
  height: 100vh;
  background-color: #000;
}

.modal-backdrop.show {
  opacity: 0.5;
}

@media (max-width: 991px) {
  .navbar-nav {
    margin-top: 1rem;
  }

  .nav-item {
    margin: 0.25rem 0;
  }

  .dropdown-menu {
    position: static;
    box-shadow: none;
    border: none;
  }
}
</style>