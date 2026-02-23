<template>
  <div class="doctor-availability">
    <div class="page-header mb-4">
      <h2>Set Availability</h2>
      <p class="text-muted">Manage your availability for the next 7 days</p>
    </div>

    <div class="row">
      <!-- Current Availability -->
      <div class="col-md-6 mb-4">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Current Availability</h5>
          </div>
          <div class="card-body">
            <div v-if="loadingAvailability" class="text-center py-4">
              <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
              </div>
            </div>

            <div v-else-if="availability.length === 0" class="text-center py-4 text-muted">
              <i class="bi bi-calendar-x" style="font-size: 2rem;"></i>
              <p class="mt-2">No availability set</p>
            </div>

            <div v-else>
              <div v-for="slot in availability" :key="slot.id" class="availability-slot mb-2">
                <div class="d-flex justify-content-between align-items-center">
                  <div>
                    <strong>{{ formatDate(slot.date) }}</strong><br>
                    <small>{{ slot.start_time }} - {{ slot.end_time }}</small>
                  </div>
                  <button
                    class="btn btn-sm btn-outline-danger"
                    @click="deleteSlot(slot.id)"
                  >
                    <i class="bi bi-trash"></i>
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Add Availability -->
      <div class="col-md-6">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Add New Availability</h5>
          </div>
          <div class="card-body">
            <form @submit.prevent="addAvailability">
              <div class="mb-3">
                <label class="form-label">Date</label>
                <input
                  type="date"
                  class="form-control"
                  v-model="availabilityForm.date"
                  :min="minDate"
                  :max="maxDate"
                  required
                />
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Start Time</label>
                  <input
                    type="time"
                    class="form-control"
                    v-model="availabilityForm.startTime"
                    required
                  />
                </div>
                <div class="col-md-6 mb-3">
                  <label class="form-label">End Time</label>
                  <input
                    type="time"
                    class="form-control"
                    v-model="availabilityForm.endTime"
                    required
                  />
                </div>
              </div>

              <div class="mb-3">
                <label class="form-label">Slot Duration (minutes)</label>
                <select class="form-select" v-model="availabilityForm.slotDuration">
                  <option value="15">15 minutes</option>
                  <option value="30">30 minutes</option>
                  <option value="45">45 minutes</option>
                  <option value="60">60 minutes</option>
                </select>
              </div>

              <div v-if="error" class="alert alert-danger">
                {{ error }}
              </div>

              <button
                type="submit"
                class="btn btn-primary w-100"
                :disabled="submitting"
              >
                <span v-if="submitting" class="spinner-border spinner-border-sm me-2"></span>
                Add Availability
              </button>
            </form>

            <hr class="my-4">

            <div class="text-center">
              <button
                class="btn btn-outline-success"
                @click="setDefaultAvailability"
                :disabled="submitting"
              >
                <i class="bi bi-calendar-plus me-2"></i>
                Set Default Schedule (9 AM - 5 PM)
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Quick Stats -->
    <div class="row mt-4">
      <div class="col-12">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">Availability Summary</h5>
          </div>
          <div class="card-body">
            <div class="row text-center">
              <div class="col-md-4">
                <h3 class="text-primary">{{ totalSlots }}</h3>
                <p class="text-muted mb-0">Total Slots</p>
              </div>
              <div class="col-md-4">
                <h3 class="text-success">{{ bookedSlots }}</h3>
                <p class="text-muted mb-0">Booked Slots</p>
              </div>
              <div class="col-md-4">
                <h3 class="text-info">{{ availableSlots }}</h3>
                <p class="text-muted mb-0">Available Slots</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'

export default {
  name: 'DoctorAvailability',
  setup() {
    const store = useStore()
    const loadingAvailability = ref(false)
    const submitting = ref(false)
    const error = ref('')

    const availabilityForm = ref({
      date: '',
      startTime: '09:00',
      endTime: '17:00',
      slotDuration: '30'
    })

    const availability = computed(() => store.getters['doctor/myAvailability'])

    const totalSlots = computed(() => availability.value.length)
    const bookedSlots = computed(() => availability.value.filter(s => s.isBooked).length)
    const availableSlots = computed(() => totalSlots.value - bookedSlots.value)

    const minDate = computed(() => {
      const today = new Date()
      return today.toISOString().split('T')[0]
    })

    const maxDate = computed(() => {
      const today = new Date()
      const maxDate = new Date(today.setDate(today.getDate() + 7))
      return maxDate.toISOString().split('T')[0]
    })

    const fetchAvailability = async () => {
      loadingAvailability.value = true
      try {
        await store.dispatch('doctor/fetchAvailability')
      } catch (err) {
        console.error('Error fetching availability:', err)
      } finally {
        loadingAvailability.value = false
      }
    }

    const addAvailability = async () => {
      if (availabilityForm.value.startTime >= availabilityForm.value.endTime) {
        error.value = 'End time must be after start time'
        return
      }

      submitting.value = true
      error.value = ''

      try {
        await store.dispatch('doctor/updateAvailability', availabilityForm.value)
        await fetchAvailability()
        resetForm()
        alert('Availability added successfully!')
      } catch (err) {
        error.value = err.response?.data?.message || 'Failed to add availability'
      } finally {
        submitting.value = false
      }
    }

    const setDefaultAvailability = async () => {
      submitting.value = true
      try {
        const today = new Date()
        const promises = []

        for (let i = 0; i < 7; i++) {
          const date = new Date(today)
          date.setDate(date.getDate() + i)
          
          promises.push(
            store.dispatch('doctor/updateAvailability', {
              date: date.toISOString().split('T')[0],
              startTime: '09:00',
              endTime: '17:00',
              slotDuration: '30'
            })
          )
        }

        await Promise.all(promises)
        await fetchAvailability()
        alert('Default schedule set for next 7 days!')
      } catch (err) {
        console.error('Error setting default availability:', err)
        alert('Failed to set default schedule')
      } finally {
        submitting.value = false
      }
    }

    const deleteSlot = async (slotId) => {
      if (confirm('Are you sure you want to delete this availability slot?')) {
        try {
          // Add delete availability action in store/services
          await fetchAvailability()
          alert('Slot deleted successfully')
        } catch (err) {
          console.error('Error deleting slot:', err)
          alert('Failed to delete slot')
        }
      }
    }

    const resetForm = () => {
      availabilityForm.value = {
        date: '',
        startTime: '09:00',
        endTime: '17:00',
        slotDuration: '30'
      }
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        weekday: 'short',
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    onMounted(() => {
      fetchAvailability()
    })

    return {
      loadingAvailability,
      submitting,
      error,
      availabilityForm,
      availability,
      totalSlots,
      bookedSlots,
      availableSlots,
      minDate,
      maxDate,
      addAvailability,
      setDefaultAvailability,
      deleteSlot,
      formatDate
    }
  }
}
</script>

<style scoped>
.doctor-availability {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.availability-slot {
  padding: 12px;
  background-color: #f8f9fa;
  border-radius: 6px;
  border-left: 3px solid #0d6efd;
}

.availability-slot:hover {
  background-color: #e9ecef;
}
</style>
