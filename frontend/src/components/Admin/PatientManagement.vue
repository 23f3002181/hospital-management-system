<template>
  <div class="patient-management">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">Patient Management</h5>
      <div class="input-group" style="max-width: 300px;">
        <input
          type="text"
          class="form-control form-control-sm"
          placeholder="Search patients..."
          v-model="searchQuery"
          @input="handleSearch"
        />
        <button class="btn btn-outline-secondary btn-sm" type="button">
          <i class="bi bi-search"></i>
        </button>
      </div>
    </div>

    <div class="table-responsive">
      <table class="table table-hover">
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Age/Gender</th>
            <th>Contact</th>
            <th>Registration Date</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="patient in filteredPatients" :key="patient.id">
            <td>{{ patient.id }}</td>
            <td>{{ patient.firstName }} {{ patient.lastName }}</td>
            <td>{{ patient.age }} / {{ patient.gender }}</td>
            <td>
              <div>{{ patient.phone }}</div>
              <small class="text-muted">{{ patient.email }}</small>
            </td>
            <td>{{ formatDate(patient.registrationDate) }}</td>
            <td>
              <div class="btn-group btn-group-sm">
                <button
                  class="btn btn-outline-info"
                  @click="$emit('view-patient', patient)"
                >
                  <i class="bi bi-eye"></i>
                </button>
                <button
                  class="btn btn-outline-danger"
                  @click="$emit('delete-patient', patient)"
                >
                  <i class="bi bi-trash"></i>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import { ref, computed } from 'vue'

export default {
  name: 'PatientManagement',
  props: {
    patients: {
      type: Array,
      required: true
    }
  },
  emits: ['view-patient', 'delete-patient'],
  setup(props) {
    const searchQuery = ref('')

    const filteredPatients = computed(() => {
      if (!searchQuery.value) return props.patients

      const query = searchQuery.value.toLowerCase()
      return props.patients.filter(p =>
        `${p.firstName} ${p.lastName}`.toLowerCase().includes(query) ||
        p.phone.includes(query) ||
        p.email.toLowerCase().includes(query)
      )
    })

    const handleSearch = () => {
      // Search is reactive through computed property
    }

    const formatDate = (date) => {
      return new Date(date).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'short',
        day: 'numeric'
      })
    }

    return {
      searchQuery,
      filteredPatients,
      handleSearch,
      formatDate
    }
  }
}
</script>

<style scoped>
.table th {
  background-color: #f8f9fa;
  font-weight: 600;
  text-transform: uppercase;
  font-size: 0.85rem;
  color: #6c757d;
}
</style>