<template>
  <div class="container-fluid py-4 bg-light min-vh-100">
    <!-- Header -->
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-primary mb-1">
          <i class="fas fa-user-graduate me-2"></i>
          Student Dashboard
        </h2>

        <p class="text-muted mb-0">
          Welcome,
          <strong>{{ student.name }}</strong>
        </p>
      </div>

      <div>
        <button
          class="btn btn-outline-primary me-2"
          @click="router.push('/student/profile')"
        >
          <i class="fas fa-user-edit me-1"></i>
          Edit Profile
        </button>

        <button
          class="btn btn-outline-secondary me-2"
          @click="router.push('/student-history')"
        >
          <i class="fas fa-history me-1"></i>
          History
        </button>

        <button class="btn btn-danger" @click="logout">
          <i class="fas fa-sign-out-alt me-1"></i>
          Logout
        </button>
      </div>
    </div>

    <!-- Student Details -->

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row">
          <div class="col-md-4">
            <h6 class="text-muted">Branch</h6>

            <h5>{{ student.branch }}</h5>
          </div>

          <div class="col-md-4">
            <h6 class="text-muted">CGPA</h6>

            <h5>{{ student.cgpa }}</h5>
          </div>

          <div class="col-md-4 text-md-end">
            <h6 class="text-muted">Status</h6>

            <span class="badge bg-success px-3 py-2"> Active </span>
          </div>
        </div>
      </div>
    </div>

    <!-- Statistics -->

    <div class="row mb-4">
      <div class="col-md-6">
        <div class="card shadow border-0">
          <div class="card-body text-center">
            <i class="fas fa-briefcase fa-2x text-primary mb-3"></i>

            <h5>Available Drives</h5>

            <h2 class="fw-bold text-primary">
              {{ student.available_drives }}
            </h2>
          </div>
        </div>
      </div>

      <div class="col-md-6">
        <div class="card shadow border-0">
          <div class="card-body text-center">
            <i class="fas fa-file-alt fa-2x text-success mb-3"></i>

            <h5>Applied Drives</h5>

            <h2 class="fw-bold text-success">
              {{ student.applications }}
            </h2>
          </div>
        </div>
      </div>
    </div>

    <!-- Search -->

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row align-items-center">
          <div class="col-md-6">
            <h5 class="mb-0">
              <i class="fas fa-search me-2"></i>

              Search Placement Drives
            </h5>
          </div>

          <div class="col-md-6">
            <input
              v-model="search"
              class="form-control"
              placeholder="Search by Drive, Company or Job Title"
            />
          </div>
        </div>
      </div>
    </div>

    <!-- Available Drives -->

    <div class="card shadow border-0 mb-5">
      <div class="card-header bg-primary text-white">
        <h5 class="mb-0">
          <i class="fas fa-building me-2"></i>

          Available Placement Drives
        </h5>
      </div>

      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>#</th>

              <th>Drive</th>

              <th>Company</th>

              <th>Job Title</th>

              <th>Salary</th>

              <th>Location</th>

              <th>Deadline</th>

              <th width="220">Action</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="(drive, index) in filteredDrives" :key="drive.drive_id">
              <td>{{ index + 1 }}</td>

              <td>{{ drive.drive_name }}</td>

              <td>{{ drive.company }}</td>

              <td>{{ drive.job_title }}</td>

              <td>₹ {{ drive.salary }} LPA</td>

              <td>{{ drive.location }}</td>

              <td>{{ drive.deadline }}</td>

     <td>
  <div class="d-flex justify-content-center gap-2">

    <button
      class="btn btn-outline-primary btn-sm"
      @click="viewDrive(drive.drive_id)"
    >
      <i class="fas fa-eye me-1"></i>
      View
    </button>

    <button
      class="btn btn-success btn-sm"
      @click="applyDrive(drive.drive_id)"
    >
      <i class="fas fa-paper-plane me-1"></i>
      Apply
    </button>

  </div>
</td>
            </tr>

            <tr v-if="filteredDrives.length === 0">
              <td colspan="8" class="text-center py-4">
                No eligible placement drives found.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- My Applications -->

    <div class="card shadow border-0">
      <div class="card-header bg-success text-white">
        <h5 class="mb-0">
          <i class="fas fa-file-signature me-2"></i>

          My Applications
        </h5>
      </div>

      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>#</th>

              <th>Company</th>

              <th>Drive</th>

              <th>Job Title</th>

              <th>Status</th>

              <th>Applied On</th>

              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(application, index) in myApplications"
              :key="application.application_id"
            >
              <td>{{ index + 1 }}</td>

              <td>{{ application.company }}</td>

              <td>{{ application.drive_name }}</td>

              <td>{{ application.job_title }}</td>

              <td>
                <span
                  class="badge"
                  :class="{
                    'bg-primary': application.status === 'Applied',

                    'bg-warning text-dark':
                      application.status === 'Interview Scheduled',

                    'bg-info': application.status === 'Shortlisted',

                    'bg-success': application.status === 'Selected',

                    'bg-danger': application.status === 'Rejected',
                  }"
                >
                  {{ application.status }}
                </span>
              </td>

              <td>{{ application.applied_on }}</td>

              <td>
                <button
                  class="btn btn-outline-success btn-sm"
                  @click="viewDrive(application.drive_id)"
                >
                  View
                </button>
              </td>
            </tr>

            <tr v-if="myApplications.length === 0">
              <td colspan="7" class="text-center py-4">
                You have not applied to any drives yet.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const token = localStorage.getItem("token");

const headers = {
  Authorization: `Bearer ${token}`,
  "Content-Type": "application/json",
};

const student = ref({});

const availableDrives = ref([]);

const myApplications = ref([]);

const search = ref("");

/* ---------------- Dashboard ---------------- */

const loadStudent = async () => {
  const res = await fetch("http://127.0.0.1:5000/api/student/dashboard", {
    headers,
  });

  if (res.ok) {
    student.value = await res.json();
  }
};

/* ---------------- Drives ---------------- */

const loadDrives = async () => {
  const res = await fetch("http://127.0.0.1:5000/api/student/drives", {
    headers,
  });

  if (res.ok) {
    availableDrives.value = await res.json();
  }
};

/* ---------------- Applications ---------------- */

const loadApplications = async () => {
  const res = await fetch("http://127.0.0.1:5000/api/student/applications", {
    headers,
  });

  if (res.ok) {
    myApplications.value = await res.json();
  }
};

/* ---------------- Search ---------------- */

const filteredDrives = computed(() => {
  if (!search.value.trim()) {
    return availableDrives.value;
  }

  const keyword = search.value.toLowerCase();

  return availableDrives.value.filter((drive) => {
    return (
      drive.drive_name.toLowerCase().includes(keyword) ||
      drive.company.toLowerCase().includes(keyword) ||
      drive.job_title.toLowerCase().includes(keyword)
    );
  });
});

/* ---------------- Apply ---------------- */

const applyDrive = async (driveId) => {
  if (!confirm("Apply for this placement drive?")) return;

  const res = await fetch(
    `http://127.0.0.1:5000/api/student/drives/${driveId}/apply`,

    {
      method: "POST",
      headers,
    },
  );

  const data = await res.json();

  alert(data.message);

  if (res.ok) {
    loadStudent();
    loadDrives();
    loadApplications();
  }
};

/* ---------------- View Drive ---------------- */

const viewDrive = (driveId) => {
  router.push(`/student/drive/${driveId}`);
};

/* ---------------- Logout ---------------- */

const logout = () => {
  localStorage.removeItem("token");

  localStorage.removeItem("role");

  router.push("/login");
};

onMounted(() => {
  loadStudent();

  loadDrives();

  loadApplications();
});

</script>


<style scoped>
.min-vh-100 {
  min-height: 100vh;
}

.card {
  border-radius: 12px;
}

.card-header {
  font-weight: 600;
}

.table th {
  white-space: nowrap;
  font-weight: 600;
}

.table td {
  vertical-align: middle;
}

.btn {
  border-radius: 8px;
}

.badge {
  font-size: 0.85rem;
  padding: 0.5rem 0.8rem;
}

.form-control {
  border-radius: 8px;
}

.card:hover {
  transform: translateY(-2px);
  transition: 0.2s ease;
}

.table-hover tbody tr:hover {
  background-color: #f8f9fa;
}
</style>