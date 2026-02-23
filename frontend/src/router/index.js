import { createRouter, createWebHistory } from 'vue-router'
import store from '../store'

// Home and General Views
import Home from '../views/Home.vue'


// Auth Views
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'

// Admin Views
import AdminDashboard from '../views/Admin/Dashboard.vue'
import DoctorsList from '../views/Admin/DoctorsList.vue'
import PatientsList from '../views/Admin/PatientsList.vue'
import AllAppointments from '../views/Admin/AllAppointments.vue'

// Doctor Views
import DoctorDashboard from '../views/Doctor/Dashboard.vue'
import DoctorAppointments from '../views/Doctor/Appointments.vue'
import PatientHistory from '../views/Doctor/PatientHistory.vue'
import DoctorAvailability from '../views/Doctor/Availability.vue'

// Patient Views
import PatientDashboard from '../views/Patient/Dashboard.vue'
import BookAppointment from '../views/Patient/BookAppointment.vue'
import MyAppointments from '../views/Patient/MyAppointments.vue'
import TreatmentHistory from '../views/Patient/TreatmentHistory.vue'
import Profile from '../views/Patient/Profile.vue'


const routes = [
  {
    path: '/',
    name: 'Home',
    component: Home,
    meta: { guest: true }
  },
  {
    path: '/about',
    name: 'About',
    component: () => import('../views/About.vue'),
    meta: { guest: true }
  },
  {
    path: '/services',
    name: 'Services',
    component: () => import('../views/Services.vue'),
    meta: { guest: true }
  },
  {
    path: '/contact',
    name: 'Contact',
    component: () => import('../views/Contact.vue'),
    meta: { guest: true }
  },
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { guest: true }
  },
  {
    path: '/register',
    name: 'Register',
    component: Register,
    meta: { guest: true }
  },
  
  // Admin Routes
  {
    path: '/admin',
    redirect: '/admin/dashboard',
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/dashboard',
    name: 'AdminDashboard',
    component: AdminDashboard,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/doctors',
    name: 'DoctorsList',
    component: DoctorsList,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/patients',
    name: 'PatientsList',
    component: PatientsList,
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/admin/appointments',
    name: 'AllAppointments',
    component: AllAppointments,
    meta: { requiresAuth: true, role: 'admin' }
  },

  // Doctor Routes
  {
    path: '/doctor',
    redirect: '/doctor/dashboard',
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/dashboard',
    name: 'DoctorDashboard',
    component: DoctorDashboard,
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/appointments',
    name: 'DoctorAppointments',
    component: DoctorAppointments,
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/patient/:id',
    name: 'PatientHistory',
    component: PatientHistory,
    meta: { requiresAuth: true, role: 'doctor' }
  },
  {
    path: '/doctor/availability',
    name: 'DoctorAvailability',
    component: DoctorAvailability,
    meta: { requiresAuth: true, role: 'doctor' }
  },

  // Patient Routes
  {
    path: '/patient',
    redirect: '/patient/dashboard',
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/patient/dashboard',
    name: 'PatientDashboard',
    component: PatientDashboard,
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/patient/book-appointment',
    name: 'BookAppointment',
    component: BookAppointment,
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/patient/appointments',
    name: 'MyAppointments',
    component: MyAppointments,
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/patient/history',
    name: 'TreatmentHistory',
    component: TreatmentHistory,
    meta: { requiresAuth: true, role: 'patient' }
  },
  {
    path: '/patient/profile',
    name: 'Profile',
    component: Profile,
    meta: { requiresAuth: true, role: 'patient' }
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

// Navigation Guards
router.beforeEach((to, from, next) => {
  const isAuthenticated = store.getters['auth/isAuthenticated']
  const userRole = store.getters['auth/userRole']

  if (to.meta.requiresAuth && !isAuthenticated) {
    next('/login')
  } else if (to.meta.guest && isAuthenticated) {
    // Redirect to appropriate dashboard if already logged in
    if (userRole === 'admin') {
      next('/admin/dashboard')
    } else if (userRole === 'doctor') {
      next('/doctor/dashboard')
    } else if (userRole === 'patient') {
      next('/patient/dashboard')
    }
  } else if (to.meta.role && to.meta.role !== userRole) {
    // Redirect if trying to access unauthorized role
    next('/')
  } else {
    next()
  }
})

export default router