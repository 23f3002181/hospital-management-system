<template>
  <div class="home-page">
    <!-- Hero Section -->
    <section class="hero-section">
      <div class="container">
        <div class="row align-items-center">
          <div class="col-lg-6">
            <div class="hero-content">
              <h1 class="display-4 fw-bold mb-4">
                Your Health, <br>
                <span class="text-primary">Our Priority</span>
              </h1>
              <p class="lead mb-4">
                Experience world-class healthcare with our comprehensive Hospital Management System. 
                Book appointments, access medical records, and connect with top doctors - all in one place.
              </p>
              <div class="hero-buttons">
                <router-link to="/register" class="btn btn-primary btn-lg me-3">
                  Get Started <i class="bi bi-arrow-right ms-2"></i>
                </router-link>
                <router-link to="/about" class="btn btn-outline-primary btn-lg">
                  Learn More
                </router-link>
              </div>
              <div class="hero-stats mt-5">
                <div class="row">
                  <div class="col-4">
                    <h3 class="fw-bold text-primary">50+</h3>
                    <p class="text-muted mb-0">Expert Doctors</p>
                  </div>
                  <div class="col-4">
                    <h3 class="fw-bold text-primary">1000+</h3>
                    <p class="text-muted mb-0">Happy Patients</p>
                  </div>
                  <div class="col-4">
                    <h3 class="fw-bold text-primary">24/7</h3>
                    <p class="text-muted mb-0">Support</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
          <div class="col-lg-6 text-center">
            <div class="hero-image">
              <img 
                :src="heroImage"
                alt="Healthcare"
                class="img-fluid rounded-4 shadow-lg"
              />
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Features Section -->
    <section class="features-section py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="display-5 fw-bold">Why Choose Us</h2>
          <p class="lead text-muted">Comprehensive healthcare solutions at your fingertips</p>
        </div>
        <div class="row g-4">
          <div class="col-md-4">
            <div class="feature-card text-center p-4">
              <div class="feature-icon mb-3">
                <i class="bi bi-calendar-check"></i>
              </div>
              <h4>Easy Appointments</h4>
              <p class="text-muted">
                Book appointments with your preferred doctors in just a few clicks. 
                View available time slots and get instant confirmation.
              </p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="feature-card text-center p-4">
              <div class="feature-icon mb-3">
                <i class="bi bi-file-medical"></i>
              </div>
              <h4>Medical Records</h4>
              <p class="text-muted">
                Access your complete medical history, prescriptions, and treatment records 
                anytime, anywhere. Export and share with ease.
              </p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="feature-card text-center p-4">
              <div class="feature-icon mb-3">
                <i class="bi bi-person-badge"></i>
              </div>
              <h4>Expert Doctors</h4>
              <p class="text-muted">
                Connect with experienced specialists across multiple departments. 
                View doctor profiles, qualifications, and patient reviews.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- Departments Section -->
    <section class="departments-section py-5 bg-light">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="display-5 fw-bold">Our Departments</h2>
          <p class="lead text-muted">Specialized care across various medical fields</p>
        </div>
        <div class="row g-4">
          <div class="col-md-3 col-sm-6" v-for="dept in departments" :key="dept.name">
            <div class="department-card">
              <div class="department-icon" :style="{ backgroundColor: dept.color }">
                <i :class="dept.icon"></i>
              </div>
              <h5 class="mt-3">{{ dept.name }}</h5>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- How It Works Section -->
    <section class="how-it-works-section py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="display-5 fw-bold">How It Works</h2>
          <p class="lead text-muted">Get started in 3 simple steps</p>
        </div>
        <div class="row g-4">
          <div class="col-md-4">
            <div class="step-card text-center">
              <div class="step-number">1</div>
              <h4 class="mt-3">Register</h4>
              <p class="text-muted">
                Create your account with basic information. It's quick, easy, and secure.
              </p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="step-card text-center">
              <div class="step-number">2</div>
              <h4 class="mt-3">Book Appointment</h4>
              <p class="text-muted">
                Choose your preferred doctor and time slot. Get instant confirmation.
              </p>
            </div>
          </div>
          <div class="col-md-4">
            <div class="step-card text-center">
              <div class="step-number">3</div>
              <h4 class="mt-3">Get Treatment</h4>
              <p class="text-muted">
                Visit the hospital at your scheduled time and receive quality healthcare.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA Section -->
    <section class="cta-section py-5">
      <div class="container">
        <div class="cta-card text-center p-5">
          <h2 class="display-5 fw-bold text-white mb-4">Ready to Get Started?</h2>
          <p class="lead text-white mb-4">
            Join thousands of patients who trust us with their healthcare needs.
          </p>
          <router-link to="/register" class="btn btn-light btn-lg">
            Register Now <i class="bi bi-arrow-right ms-2"></i>
          </router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script>
import { ref } from 'vue'
import heroImage from '@/assets/images/hero-image.jpeg'

export default {
  name: 'Home',
  setup() {
    const departments = ref([
      { name: 'Cardiology', icon: 'bi bi-heart-pulse', color: '#ff6b6b' },
      { name: 'Neurology', icon: 'bi bi-activity', color: '#4ecdc4' },
      { name: 'Orthopedics', icon: 'bi bi-bandaid', color: '#45b7d1' },
      { name: 'Pediatrics', icon: 'bi bi-emoji-smile', color: '#f9ca24' },
      { name: 'Dermatology', icon: 'bi bi-droplet', color: '#95afc0' },
      { name: 'Psychiatry', icon: 'bi bi-person-check', color: '#a29bfe' },
      { name: 'Gynecology', icon: 'bi bi-gender-female', color: '#fd79a8' },
      { name: 'General Medicine', icon: 'bi bi-hospital', color: '#0984e3' }
    ])

    return {
      departments,
      heroImage
    }
  }
}
</script>

<style scoped>
/* ===== Hero Section ===== */
.hero-section {
  padding: 100px 0;
  background: linear-gradient(135deg, #bac2cd, #f5f7fb);
}

.hero-content h1 {
  line-height: 1.2;
  letter-spacing: 0.5px;
}

.hero-content .lead {
  color: #5f6c80;
}

.hero-buttons .btn-primary {
  border-radius: 999px;
}

.hero-buttons .btn-outline-primary {
  border-radius: 999px;
}

.hero-stats h3 {
  margin-bottom: 0.25rem;
  font-size: 1.6rem;
}

.hero-stats p {
  font-size: 0.9rem;
}

/* Image float animation */
.hero-image img {
  animation: float 3s ease-in-out infinite;
  border-radius: 24px;
}

@keyframes float {
  0%, 100% {
    transform: translateY(0px);
  }
  50% {
    transform: translateY(-12px);
  }
}

/* ===== Features Section ===== */
.features-section {
  background-color: #f5f7fb;
}

.feature-card {
  background: #ffffff;
  border-radius: 18px;
  border: 1px solid #edf2f7;
  box-shadow: 0 16px 40px rgba(15, 23, 42, 0.05);
  transition: transform 0.3s ease, box-shadow 0.3s ease, border-color 0.3s ease;
  height: 100%;
}

.feature-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 24px 60px rgba(15, 23, 42, 0.12);
  border-color: #bcd8ff;
}

.feature-icon {
  width: 64px;
  height: 64px;
  border-radius: 999px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 1rem;
  background: #e3f2ff;
  font-size: 1.8rem;
  color: #0d6efd;
}

/* ===== Departments Section ===== */
.departments-section {
  background-color: #f5f7fb;
}

.department-card {
  background: #ffffff;
  padding: 24px;
  border-radius: 16px;
  text-align: center;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  cursor: pointer;
  box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05);
  border-top: 3px solid transparent;
}

.department-card:hover {
  transform: translateY(-6px);
  box-shadow: 0 18px 40px rgba(15, 23, 42, 0.12);
  border-top-color: #0d6efd;
}

.department-icon {
  width: 72px;
  height: 72px;
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  font-size: 2rem;
  color: #ffffff;
}

/* ===== How It Works Section ===== */
.how-it-works-section {
  background-color: #ffffff;
}

.step-card {
  padding: 30px;
  border-radius: 16px;
  background: #f8fafc;
  box-shadow: 0 10px 30px rgba(15, 23, 42, 0.05);
}

.step-number {
  width: 72px;
  height: 72px;
  border-radius: 999px;
  background: linear-gradient(135deg, #0d6efd 0%, #00b4d8 100%);
  color: #ffffff;
  font-size: 2rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
}

/* ===== CTA Section ===== */
.cta-section {
  background-color: #f5f7fb;
}

.cta-card {
  background: linear-gradient(135deg, #0d6efd 0%, #00b4d8 100%);
  border-radius: 24px;
  box-shadow: 0 24px 60px rgba(13, 110, 253, 0.35);
}

.cta-card .btn {
  border-radius: 999px;
  padding-inline: 2.5rem;
}

/* ===== Typography Tweaks ===== */
h2.display-5 {
  letter-spacing: 0.4px;
}

.lead.text-muted {
  color: #6b7280 !important;
}

/* ===== Responsive ===== */
@media (max-width: 768px) {
  .hero-section {
    padding: 60px 0 40px;
  }

  .hero-content h1 {
    font-size: 2.1rem;
  }

  .hero-image {
    margin-top: 30px;
  }

  .hero-buttons .btn {
    width: 100%;
    margin-bottom: 10px;
  }

  .hero-stats .col-4 {
    text-align: left;
  }
}
</style>
