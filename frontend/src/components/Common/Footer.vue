<template>
  <footer class="footer">
    <div class="container-fluid">
      <div class="row">
        <div class="col-md-6">
          <p class="mb-0">
            <i class="bi bi-hospital me-2"></i>
            <strong>Hospital Management System</strong>
          </p>
          <p class="text-muted small mb-0">
            &copy; {{ currentYear }} All rights reserved.
          </p>
        </div>
        <div class="col-md-6 text-md-end">
          <div class="footer-links">
            <a href="#" class="footer-link">Privacy Policy</a>
            <span class="separator">|</span>
            <a href="#" class="footer-link">Terms of Service</a>
            <span class="separator">|</span>
            <a href="#" class="footer-link">Contact Us</a>
            <span class="separator">|</span>
            <a href="#" class="footer-link">Help</a>
          </div>
          <p class="text-muted small mb-0 mt-2">
            Version 1.0.0
          </p>
        </div>
      </div>
    </div>
  </footer>
</template>

<script>
import { computed } from 'vue'

export default {
  name: 'Footer',
  setup() {
    const currentYear = computed(() => new Date().getFullYear())

    return {
      currentYear
    }
  }
}
</script>

<style scoped>
.footer {
  background-color: #f8f9fa;
  padding: 1.5rem 0;
  margin-top: auto;
  border-top: 1px solid #e9ecef;
}

.footer-links {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  flex-wrap: wrap;
}

.footer-link {
  color: #6c757d;
  text-decoration: none;
  font-size: 0.9rem;
  transition: color 0.3s;
}

.footer-link:hover {
  color: #0d6efd;
}

.separator {
  margin: 0 0.75rem;
  color: #dee2e6;
}

@media (max-width: 768px) {
  .footer {
    text-align: center;
  }

  .footer .col-md-6 {
    margin-bottom: 1rem;
  }

  .footer-links {
    justify-content: center;
    margin-top: 1rem;
  }

  .footer .text-md-end {
    text-align: center !important;
  }
}
</style>