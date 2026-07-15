<template>
  <div class="container py-4">

    <div class="card shadow">

      <!-- Header -->
      <div class="card-header d-flex justify-content-between align-items-center">

        <h4 class="mb-0">
          {{ company.company }}
        </h4>

        <div>
          <router-link
            to="/student/history"
            class="btn btn-outline-secondary btn-sm me-2"
          >
            History
          </router-link>

          <button
            class="btn btn-danger btn-sm"
            @click="logout"
          >
            Logout
          </button>
        </div>

      </div>

      <!-- Body -->
      <div class="card-body">

        <!-- Overview -->
        <h5>Overview</h5>

        <p class="text-muted">
          {{ company.description || "No description available." }}
        </p>

        <hr>

        <!-- Current Drives -->
        <h5 class="mb-3">Current Drives</h5>

        <div
          v-if="drives.length"
          v-for="drive in drives"
          :key="drive.id"
          class="border rounded p-3 mb-3 d-flex justify-content-between align-items-center"
        >

          <div>
            <h6 class="mb-1">{{ drive.drive_name }}</h6>

            <small class="text-muted">
              {{ drive.location }}
            </small>
          </div>

          <button
            class="btn btn-primary btn-sm"
            @click="viewDrive(drive.id)"
          >
            View Details
          </button>

        </div>

        <div
          v-else
          class="alert alert-info"
        >
          No active drives available.
        </div>

      </div>

    </div>

  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";

const route = useRoute();
const router = useRouter();

const company = ref({});
const drives = ref([]);

const companyId = route.params.companyId;

const fetchCompany = async () => {
  try {
    const token = localStorage.getItem("token");

    const response = await fetch(
      `http://127.0.0.1:5000/api/student/company/${companyId}`,
      {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      }
    );

    const data = await response.json();

    company.value = data.company;
    drives.value = data.drives;

  } catch (error) {
    console.error(error);
  }
};

const viewDrive = (Id) => {
  router.push(`/student/drive/${Id}`);
};

const logout = () => {
  localStorage.removeItem("token");
  router.push("/student/login");
};

onMounted(fetchCompany);
</script>

<style scoped>
.card {
  border-radius: 10px;
}

.card-header {
  background: #fff;
  border-bottom: 1px solid #ddd;
}

.border {
  transition: 0.2s;
}

.border:hover {
  background: #f8f9fa;
}

h5 {
  font-weight: 600;
}

.btn-primary {
  min-width: 110px;
}
</style>