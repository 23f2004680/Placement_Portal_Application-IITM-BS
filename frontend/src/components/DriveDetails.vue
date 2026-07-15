<template>
  <div class="container-fluid bg-light min-vh-100 py-5">
    <div class="container">
      <!-- Header -->

      <div class="card shadow border-0 mb-4">
        <div class="card-body">
          <div class="row align-items-center">
            <div class="col-md-8">
              <h2 class="fw-bold text-primary">
                {{ drive.drive_name }}
              </h2>

              <h5 class="text-muted">
                {{ drive.company }}
              </h5>
            </div>

            <div class="col-md-4 text-center">
              <i class="fas fa-building fa-5x text-primary"></i>
            </div>
          </div>
        </div>
      </div>

      <!-- Job Information -->

      <div class="card shadow border-0 mb-4">
        <div class="card-header bg-primary text-white">
          <h5 class="mb-0">
            <i class="fas fa-briefcase me-2"></i>

            Job Information
          </h5>
        </div>

        <div class="card-body">
          <div class="row">
            <div class="col-md-6 mb-3">
              <strong>Job Title</strong>

              <p>{{ drive.job_title }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Job Type</strong>

              <p>{{ drive.job_type }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Salary</strong>

              <p>₹ {{ drive.salary }} LPA</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Vacancies</strong>

              <p>{{ drive.vacancies }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Location</strong>

              <p>{{ drive.location }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Deadline</strong>

              <p>{{ formattedDeadline }}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- Eligibility -->

      <div class="card shadow border-0 mb-4">
        <div class="card-header bg-success text-white">
          <h5 class="mb-0">
            <i class="fas fa-user-check me-2"></i>

            Eligibility
          </h5>
        </div>

        <div class="card-body">
          <div class="row">
            <div class="col-md-6 mb-3">
              <strong>Eligible Branches</strong>

              <p>{{ drive.eligible_branches }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Minimum CGPA</strong>

              <p>{{ drive.min_cgpa }}</p>
            </div>

            <div class="col-md-6 mb-3">
              <strong>Passout Year</strong>

              <p>
                {{ drive.start_year }}

                -

                {{ drive.end_year }}
              </p>
            </div>
          </div>
        </div>
      </div>

      <!-- Description -->

      <div class="card shadow border-0 mb-4">
        <div class="card-header bg-warning">
          <h5 class="mb-0">
            <i class="fas fa-file-alt me-2"></i>

            Job Description
          </h5>
        </div>

        <div class="card-body">
          {{ drive.description }}
        </div>
      </div>

      <!-- Buttons -->

      <div class="d-flex justify-content-between">
        <div>
          <button
            v-if="!drive.already_applied"
            class="btn btn-success me-2"
            @click="applyDrive"
          >
            <i class="fas fa-paper-plane me-2"></i>

            Apply Now
          </button>

          <button v-else class="btn btn-secondary" disabled>
            <i class="fas fa-check me-2"></i>

            Already Applied
          </button>
        </div>

        <button class="btn btn-outline-dark" @click="goBack">
          <i class="fas fa-arrow-left me-2"></i>

          Go Back
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { useRoute, useRouter } from "vue-router";

const route = useRoute();
const router = useRouter();

const drive = ref({});

const token = localStorage.getItem("token");

const formattedDeadline = computed(() => {
  if (!drive.value.deadline) return "";

  return new Date(drive.value.deadline).toLocaleDateString();
});

const fetchDrive = async () => {
  const response = await fetch(
    `http://127.0.0.1:5000/api/drives/${route.params.id}`,

    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
  );

  drive.value = await response.json();
};

const applyDrive = async () => {
  const response = await fetch(
    `http://127.0.0.1:5000/api/student/drives/${drive.value.id}/apply`,

    {
      method: "POST",

      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
  );

  const data = await response.json();

  alert(data.message);

  if (response.ok) {
    drive.value.already_applied = true;
  }
};

const goBack = () => {
  router.back();
};

onMounted(fetchDrive);
</script>

<style scoped>
.min-vh-100 {
  min-height: 100vh;
}

.card {
  border-radius: 15px;
}

.card-header {
  font-weight: 600;
}

.card:hover {
  transform: translateY(-2px);
  transition: 0.2s;
}

.btn {
  border-radius: 8px;
}

p {
  margin-bottom: 0;
}

strong {
  display: block;
  margin-bottom: 4px;
}
</style>
