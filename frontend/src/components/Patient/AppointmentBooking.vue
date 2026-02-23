<template>
  <div class="appointment-booking">
    <div class="booking-progress mb-4">
      <div class="progress-steps">
        <div class="step" :class="{ active: currentStep >= 1, completed: currentStep > 1 }">
          <div class="step-number">1</div>
          <div class="step-label">Select Department</div>
        </div>
        <div class="step" :class="{ active: currentStep >= 2, completed: currentStep > 2 }">
          <div class="step-number">2</div>
          <div class="step-label">Choose Doctor</div>
        </div>
        <div class="step" :class="{ active: currentStep >= 3, completed: currentStep > 3 }">
          <div class="step-number">3</div>
          <div class="step-label">Select Date & Time</div>
        </div>
        <div class="step" :class="{ active: currentStep === 4 }">
          <div class="step-number">4</div>
          <div class="step-label">Confirm</div>
        </div>
      </div>
    </div>

    <div class="booking-content">
      <slot></slot>
    </div>

    <div class="booking-actions mt-4">
      <button
        v-if="currentStep > 1"
        class="btn btn-secondary"
        @click="$emit('previous')"
      >
        <i class="bi bi-arrow-left me-2"></i>Previous
      </button>
      <button
        v-if="currentStep < 4"
        class="btn btn-primary ms-auto"
        @click="$emit('next')"
        :disabled="!canProceed"
      >
        Next<i class="bi bi-arrow-right ms-2"></i>
      </button>
      <button
        v-if="currentStep === 4"
        class="btn btn-success ms-auto"
        @click="$emit('confirm')"
        :disabled="isConfirming"
      >
        <span v-if="isConfirming" class="spinner-border spinner-border-sm me-2"></span>
        Confirm Booking
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AppointmentBooking',
  props: {
    currentStep: {
      type: Number,
      required: true
    },
    canProceed: {
      type: Boolean,
      default: false
    },
    isConfirming: {
      type: Boolean,
      default: false
    }
  },
  emits: ['previous', 'next', 'confirm']
}
</script>

<style scoped>
.booking-progress {
  background-color: #f8f9fa;
  padding: 20px;
  border-radius: 8px;
}

.progress-steps {
  display: flex;
  justify-content: space-between;
  align-items: center;
  position: relative;
}

.progress-steps::before {
  content: '';
  position: absolute;
  top: 20px;
  left: 0;
  right: 0;
  height: 2px;
  background-color: #e9ecef;
  z-index: 0;
}

.step {
  display: flex;
  flex-direction: column;
  align-items: center;
  position: relative;
  z-index: 1;
}

.step-number {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background-color: #e9ecef;
  color: #6c757d;
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: 600;
  margin-bottom: 8px;
  transition: all 0.3s;
}

.step.active .step-number {
  background-color: #0d6efd;
  color: white;
}

.step.completed .step-number {
  background-color: #198754;
  color: white;
}

.step-label {
  font-size: 0.85rem;
  color: #6c757d;
  text-align: center;
  max-width: 100px;
}

.step.active .step-label {
  color: #0d6efd;
  font-weight: 600;
}

.booking-actions {
  display: flex;
  justify-content: space-between;
}

@media (max-width: 768px) {
  .progress-steps {
    flex-direction: column;
    gap: 20px;
  }

  .progress-steps::before {
    display: none;
  }
}
</style>