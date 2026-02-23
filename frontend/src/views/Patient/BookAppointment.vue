<template>
  <div class="book-appointment">
    <div class="page-header mb-4">
      <h2>Book Appointment</h2>
      <p class="text-muted">Schedule an appointment with a doctor</p>
    </div>

    <div class="row">
      <!-- Step 1: Select Department -->
      <div class="col-md-12 mb-4">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">
              <span class="badge bg-primary me-2">1</span>
              Select Department
            </h5>
          </div>
          <div class="card-body">
            <div v-if="loadingDepartments" class="text-center py-4">
              <div class="spinner-border text-primary" role="status"></div>
            </div>
            <div v-else class="row">
              <div v-for="dept in departments" :key="dept.id" class="col-md-4 mb-3">
                <div
                  class="department-option"
                  :class="{ selected: selectedDepartment === dept.id }"
                  @click="selectDepartment(dept.id)"
                >
                  <h6>{{ dept.name }}</h6>
                  <p class="small text-muted mb-2">{{ dept.description }}</p>
                  <span class="badge bg-info">{{ dept.doctors_count }} Doctors</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Step 2: Select Doctor -->
      <div class="col-md-12 mb-4" v-if="selectedDepartment">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">
              <span class="badge bg-primary me-2">2</span>
              Select Doctor
            </h5>
          </div>
          <div class="card-body">
            <div v-if="loadingDoctors" class="text-center py-4">
              <div class="spinner-border text-primary" role="status"></div>
            </div>
            <div v-else-if="filteredDoctors.length === 0" class="text-center py-4 text-muted">
              <p>No doctors available in this department</p>
            </div>
            <div v-else class="row">
              <div v-for="doctor in filteredDoctors" :key="doctor.id" class="col-md-6 mb-3">
                <div
                  class="doctor-card"
                  :class="{ selected: selectedDoctor === doctor.id }"
                  @click="selectDoctor(doctor.id)"
                >
                  <div class="d-flex">
                    <div class="doctor-avatar me-3">
                      <i class="bi bi-person-circle"></i>
                    </div>
                    <div class="flex-grow-1">
                      <h6 class="mb-1">Dr. {{ doctor.firstName }} {{ doctor.lastName }}</h6>
                      <p class="text-muted small mb-1">{{ doctor.specialization }}</p>
                      <p class="text-muted small mb-0">
                        <i class="bi bi-mortarboard me-1"></i>{{ doctor.qualification }}
                      </p>
                      <p class="text-muted small mb-0">
                        <i class="bi bi-briefcase me-1"></i>{{ doctor.experience }} years experience
                      </p>
                    </div>
                    <div>
                      <i v-if="selectedDoctor === doctor.id" class="bi bi-check-circle-fill text-success" style="font-size: 1.5rem;"></i>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Step 3: Select Date and Time -->
      <div class="col-md-12 mb-4" v-if="selectedDoctor">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">
              <span class="badge bg-primary me-2">3</span>
              Select Date & Time
            </h5>
          </div>
          <div class="card-body">
            <div class="row mb-3">
              <div class="col-md-6">
                <label class="form-label">Select Date</label>
                <input
                  type="date"
                  class="form-control"
                  v-model="selectedDate"
                  :min="minDate"
                  :max="maxDate"
                  @change="fetchAvailableSlots"
                />
              </div>
            </div>

            <div v-if="selectedDate">
              <label class="form-label">Available Time Slots</label>
              <div v-if="loadingSlots" class="text-center py-4">
                <div class="spinner-border text-primary" role="status"></div>
              </div>
              <div v-else-if="availableSlots.length === 0" class="alert alert-warning">
                No available slots for this date. Please select another date.
              </div>
              <div v-else class="time-slots">
                <div
                  v-for="slot in availableSlots"
                  :key="slot.time"
                  class="time-slot"
                  :class="{ selected: selectedTime === slot.time, disabled: slot.isBooked }"
                  @click="!slot.isBooked && selectTime(slot.time)"
                >
                  {{ slot.time }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Step 4: Additional Notes -->
      <div class="col-md-12 mb-4" v-if="selectedTime">
        <div class="card shadow-sm">
          <div class="card-header bg-white">
            <h5 class="mb-0">
              <span class="badge bg-primary me-2">4</span>
              Additional Information (Optional)
            </h5>
          </div>
          <div class="card-body">
            <div class="mb-3">
              <label class="form-label">Reason for Visit</label>
              <textarea
                class="form-control"
                v-model="appointmentNotes"
                rows="3"
                placeholder="Briefly describe your symptoms or reason for visit..."
              ></textarea>
            </div>
          </div>
        </div>
      </div>

      <!-- Booking Summary -->
      <div class="col-md-12" v-if="selectedTime">
        <div class="card shadow-sm border-primary">
          <div class="card-header bg-primary text-white">
            <h5 class="mb-0">Appointment Summary</h5>
          </div>
          <div class="card-body">
            <div class="row">
              <div class="col-md-6">
                <p><strong>Department:</strong> {{ getDepartmentName(selectedDepartment) }}</p>
                <p><strong>Doctor:</strong> Dr. {{ getDoctorName(selectedDoctor) }}</p>
                <p><strong>Specialization:</strong> {{ getDoctorSpecialization(selectedDoctor) }}</p>
              </div>
              <div class="col-md-6">
                <p><strong>Date:</strong> {{ formatDate(selectedDate) }}</p>
                <p><strong>Time:</strong> {{ selectedTime }}</p>
                <p v-if="appointmentNotes"><strong>Notes:</strong> {{ appointmentNotes }}</p>
              </div>
            </div>

            <div v-if="error" class="alert alert-danger mt-3">
              {{ error }}
            </div>

            <div class="d-flex gap-2 mt-3">
              <button
                class="btn btn-primary flex-grow-1"
                @click="confirmBooking"
                :disabled="submitting"
              >
                <span v-if="submitting" class="spinner-border spinner-border-sm me-2"></span>
                Confirm Booking
              </button>
              <button class="btn btn-outline-secondary" @click="resetForm">
                Reset
              </button>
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
import { useRouter, useRoute } from 'vue-router'

export default {
  name: 'BookAppointment',
  setup() {
    const store = useStore()
    const router = useRouter()
    const route = useRoute()

    const loadingDepartments = ref(false)
    const loadingDoctors = ref(false)
    const loadingSlots = ref(false)
    const submitting = ref(false)
    const error = ref('')

    const selectedDepartment = ref(null)
    const selectedDoctor = ref(null)
    const selectedDate = ref('')
    const selectedTime = ref('')
    const appointmentNotes = ref('')
    const availableSlots = ref([])

    const departments = computed(() => store.getters['patient/allDepartments'])
    const doctors = computed(() => store.getters['patient/availableDoctors'])

    const filteredDoctors = computed(() => {
      if (!selectedDepartment.value) return []
      return doctors.value.filter(d => d.department_id === selectedDepartment.value)
    })

    const minDate = computed(() => {
      const tomorrow = new Date()
      tomorrow.setDate(tomorrow.getDate() + 1)
      return tomorrow.toISOString().split('T')[0]
    })

    const maxDate = computed(() => {
      const maxDate = new Date()
      maxDate.setDate(maxDate.getDate() + 7)
      return maxDate.toISOString().split('T')[0]
    })

    const fetchDepartments = async () => {
      loadingDepartments.value = true
      try {
        await store.dispatch('patient/fetchDepartments')
      } catch (err) {
        console.error('Error fetching departments:', err)
      } finally {
        loadingDepartments.value = false
      }
    }

    const selectDepartment = async (deptId) => {
      selectedDepartment.value = deptId
      selectedDoctor.value = null
      selectedDate.value = ''
      selectedTime.value = ''
      
      loadingDoctors.value = true
      try {
        const dept = departments.value.find(d => d.id === deptId)
        await store.dispatch('patient/fetchDoctors', dept.name)
      } catch (err) {
        console.error('Error fetching doctors:', err)
      } finally {
        loadingDoctors.value = false
      }
    }

    const selectDoctor = (doctorId) => {
      selectedDoctor.value = doctorId
      selectedDate.value = ''
      selectedTime.value = ''
    }

    const selectTime = (time) => {
      selectedTime.value = time
    }

    const fetchAvailableSlots = async () => {
      if (!selectedDoctor.value || !selectedDate.value) return

      loadingSlots.value = true
      try {
        const response = await store.dispatch('patient/fetchDoctorAvailability', {
          doctorId: selectedDoctor.value,
          date: selectedDate.value
        })
        
        // Generate time slots (this should come from backend)
        availableSlots.value = generateTimeSlots()
      } catch (err) {
        console.error('Error fetching slots:', err)
        availableSlots.value = []
      } finally {
        loadingSlots.value = false
      }
    }

    const generateTimeSlots = () => {
      // This is a mock - in real implementation, this should come from backend
      const slots = []
      const startHour = 9
      const endHour = 17
      
      for (let hour = startHour; hour < endHour; hour++) {
        slots.push({
          time: `${hour.toString().padStart(2, '0')}:00`,
          isBooked: Math.random() > 0.7 // Random booking status for demo
        })
        slots.push({
          time: `${hour.toString().padStart(2, '0')}:30`,
          isBooked: Math.random() > 0.7
        })
      }
      
      return slots
    }

    const confirmBooking = async () => {
      error.value = ''
      submitting.value = true

      try {
        const appointmentData = {
          doctor_id: selectedDoctor.value,
          date: selectedDate.value,
          time: selectedTime.value,
          notes: appointmentNotes.value
        }

        await store.dispatch('patient/bookAppointment', appointmentData)
        alert('Appointment booked successfully!')
        router.push('/patient/appointments')
      } catch (err) {
        error.value = err.response?.data?.message || 'Failed to book appointment. Please try again.'
      } finally {
        submitting.value = false
      }
    }

    const resetForm = () => {
      selectedDepartment.value = null
      selectedDoctor.value = null
      selectedDate.value = ''
      selectedTime.value = ''
      appointmentNotes.value = ''
      availableSlots.value = []
    }

    const getDepartmentName = (deptId) => {
      const dept = departments.value.find(d => d.id === deptId)
      return dept ? dept.name : ''
    }

    const getDoctorName = (doctorId) => {
      const doctor = doctors.value.find(d => d.id === doctorId)
      return doctor ? `${doctor.firstName} ${doctor.lastName}` : ''
    }

    const getDoctorSpecialization = (doctorId) => {
      const doctor = doctors.value.find(d => d.id === doctorId)
      return doctor ? doctor.specialization : ''
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    onMounted(() => {
      fetchDepartments()
      
      // Check if department is pre-selected from query params
      if (route.query.department) {
        selectDepartment(parseInt(route.query.department))
      }
    })

    return {
      loadingDepartments,
      loadingDoctors,
      loadingSlots,
      submitting,
      error,
      selectedDepartment,
      selectedDoctor,
      selectedDate,
      selectedTime,
      appointmentNotes,
      departments,
      filteredDoctors,
      availableSlots,
      minDate,
      maxDate,
      selectDepartment,
      selectDoctor,
      selectTime,
      fetchAvailableSlots,
      confirmBooking,
      resetForm,
      getDepartmentName,
      getDoctorName,
      getDoctorSpecialization,
      formatDate
    }
  }
}
</script>

<style scoped>
.book-appointment {
  padding: 20px;
}

.page-header h2 {
  color: #2c3e50;
  font-weight: 700;
}

.department-option,
.doctor-card {
  padding: 15px;
  border: 2px solid #e9ecef;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.department-option:hover,
.doctor-card:hover {
  border-color: #0d6efd;
  box-shadow: 0 2px 8px rgba(13, 110, 253, 0.2);
}

.department-option.selected,
.doctor-card.selected {
  border-color: #0d6efd;
  background-color: #e7f1ff;
}

.doctor-avatar {
  font-size: 3rem;
  color: #6c757d;
}

.time-slots {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
  gap: 10px;
}

.time-slot {
  padding: 12px;
  border: 2px solid #e9ecef;
  border-radius: 6px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s;
  font-weight: 500;
}

.time-slot:hover:not(.disabled) {
  border-color: #0d6efd;
  background-color: #e7f1ff;
}

.time-slot.selected {
  border-color: #0d6efd;
  background-color: #0d6efd;
  color: white;
}

.time-slot.disabled {
  background-color: #f8f9fa;
  color: #adb5bd;
  cursor: not-allowed;
  text-decoration: line-through;
}

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>