<template>
  <div class="doctor-management">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h5 class="mb-0">Doctor Management</h5>
      <button class="btn btn-primary btn-sm" @click="$emit('add-doctor')">
        <i class="bi bi-plus-circle me-1"></i>Add Doctor
      </button>
    </div>

    <div class="table-responsive">
      <table class="table table-hover">
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Specialization</th>
            <th>Experience</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="doctor in doctors" :key="doctor.id">
            <td>{{ doctor.id }}</td>
            <td>Dr. {{ doctor.firstName }} {{ doctor.lastName }}</td>
            <td>
              <span class="badge bg-info">{{ doctor.specialization }}</span>
            </td>
            <td>{{ doctor.experience }} years</td>
            <td>
              <span :class="doctor.isActive ? 'badge bg-success' : 'badge bg-danger'">
                {{ doctor.isActive ? 'Active' : 'Inactive' }}
              </span>
            </td>
            <td>
              <div class="btn-group btn-group-sm">
                <button
                  class="btn btn-outline-primary"
                  @click="$emit('edit-doctor', doctor)"
                >
                  <i class="bi bi-pencil"></i>
                </button>
                <button
                  class="btn btn-outline-danger"
                  @click="$emit('delete-doctor', doctor)"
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
export default {
  name: 'DoctorManagement',
  props: {
    doctors: {
      type: Array,
      required: true
    }
  },
  emits: ['add-doctor', 'edit-doctor', 'delete-doctor']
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

.badge {
  padding: 0.5em 0.75em;
  font-weight: 500;
}
</style>