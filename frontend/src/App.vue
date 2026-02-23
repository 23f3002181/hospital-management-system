<template>
  <div id="app">
    <!-- Navbar - Fixed at top -->
    <nav v-if="!isAuthenticated" class="navbar navbar-expand-lg navbar-light shadow-sm fixed-top"style="background-color: #e0e0e0;">
      <div class="container">
        <router-link class="navbar-brand" to="/">
          <i class="bi bi-hospital me-2"></i>
          <strong class="fs-1">Hospital Management System</strong>
        </router-link>
        
        <button 
          class="navbar-toggler" 
          type="button" 
          data-bs-toggle="collapse" 
          data-bs-target="#navbarNav"
        >
          <span class="navbar-toggler-icon"></span>
        </button>
        
        <div class="collapse navbar-collapse" id="navbarNav">
          <ul class="navbar-nav ms-auto">
            <li class="nav-item">
              <router-link class="nav-link" to="/">Home</router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/about">About</router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/services">Services</router-link>
            </li>
            <li class="nav-item">
              <router-link class="nav-link" to="/contact">Contact</router-link>
            </li>
            <li class="nav-item ms-lg-2">
              <router-link class="nav-link" to="/login">Login</router-link>
            </li>
            <li class="nav-item ms-2">
              <router-link class="nav-link" to="/register">Register</router-link>
            </li>
          </ul>
        </div>
      </div>
    </nav>

    <!-- Authenticated User Navbar -->
    <Navbar v-if="isAuthenticated" />

    <!-- Main Content -->
    <div :class="{ 'main-content': !isAuthenticated, 'authenticated-content': isAuthenticated }">
      <router-view />
    </div>

    <!-- Footer - Only show on landing pages -->
    <Footer v-if="!isAuthenticated" />
  </div>
</template>

<script>
import { computed } from 'vue'
import { useStore } from 'vuex'
import Navbar from './components/Common/Navbar.vue'
import Footer from './components/Common/Footer.vue'

export default {
  name: 'App',
  components: {
    Navbar,
    Footer
  },
  setup() {
    const store = useStore()
    const isAuthenticated = computed(() => store.getters['auth/isAuthenticated'])

    return {
      isAuthenticated
    }
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

#app {
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

/* Landing page navbar styles */
.navbar {
  padding: 1rem 2rem;
  transition: all 0.3s;
}

.navbar-brand {
  font-size: 50px;
  font-weight: 700;
  color: #090909 !important;
}

.navbar-brand i {
  font-size: 3rem;
}

.nav-link {
  font-weight: 500;
  color: #495057 !important;
  padding: 0.5rem 1rem !important;
  transition: color 0.3s;
}

.nav-link:hover {
  color: #0d6efd !important;
}

.nav-link.router-link-active {
  color: #0d6efd !important;
}

.btn-outline-primary {
  padding: 0.5rem 1.5rem;
  border-width: 2px;
}

.btn-primary {
  padding: 0.5rem 1.5rem;
}

/* Main content spacing */
.main-content {
  margin-top: 76px; /* Height of fixed navbar */
  flex: 1;
}

.authenticated-content {
  padding: 20px;
  flex: 1;
  background-color: #f8f9fa;
}

/* Utility Classes */
.btn-primary {
  background-color: #0d6efd;
  border-color: #0d6efd;
}

.btn-primary:hover {
  background-color: #eaeef4;
  border-color: #f4f7fb;
}

.card {
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  border: none;
  border-radius: 8px;
}

.card-header {
  background-color: #fff;
  border-bottom: 2px solid #f0f0f0;
  font-weight: 600;
}

/* Responsive */
@media (max-width: 991px) {
  .navbar-nav {
    margin-top: 1rem;
  }

  .nav-item {
    margin: 0.25rem 0;
  }

  .btn-outline-primary,
  .btn-primary {
    width: 100%;
    margin-top: 0.5rem;
  }
}
</style>