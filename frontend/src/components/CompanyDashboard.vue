<template>
  <div class="dashboard">
    <h1>Company Dashboard</h1>

    <div class="card">
      <div class="top">
        <h3>Welcome {{ company.name }}</h3>

        <button class="logout" @click="logout">Logout</button>
      </div>

      <div class="row my-4">
        <div class="col-md-6">
          <div class="card shadow-sm">
            <div class="card-body text-center">
              <h5>Total Drives</h5>

              <h2>{{ statistics.total_drives }}</h2>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="card shadow-sm">
            <div class="card-body text-center">
              <h5>Total Applications</h5>

              <h2>{{ statistics.total_applications }}</h2>
            </div>
          </div>
        </div>
      </div>

      <hr />

      <!-- Upcoming Drives -->

      <div class="heading">
        <h3>Upcoming Drives</h3>

        <button class="create" @click="$router.push('/create-drive')">
          Create Drive
        </button>
      </div>

      <table>
        <thead>
          <tr>
            <th>Sr No.</th>
            <th>Drive Name</th>
            <th>Status</th>
            <th>No. of Applicants</th>
            <th>Applications / Drive</th>

          </tr>
        </thead>

        <tbody>
          <tr v-for="(drive, index) in upcomingDrives" :key="drive.id">
            <td>{{ index + 1 }}</td>

            <td>{{ drive.drive_name }}</td>

            <td>
              <span
                class="badge"
                :class="{
                  'bg-warning': drive.status === 'pending',

                  'bg-success': drive.status === 'approved',

                  'bg-danger': drive.status === 'rejected',

                  'bg-secondary': drive.status === 'completed',
                }"
              >
                {{ drive.status }}
              </span>
            </td>
<td> {{drive.applications}}</td>
            <td>
              <button
                class="btn btn-outline-primary btn-sm me-2"
                @click="viewApplications(drive.id)"
              >
                View Applications
              </button>

              <button
                v-if="drive.status === 'approved'"
                class="btn btn-warning btn-sm"
                @click="completeDrive(drive.id)"
              >
                Mark Complete
              </button>
            </td>
          </tr>
        </tbody>
      </table>

      <br />

      <!-- Closed Drives -->

      <h3>Closed Drives</h3>

      <table>
        <thead>
          <tr>
            <th>Sr No.</th>
            <th>Drive Name</th>
            <th>Action</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="(drive, index) in closedDrives" :key="drive.id">
            <td>{{ index + 1 }}</td>

            <td>{{ drive.drive_name }}</td>

            <td>
              <span class="badge bg-success"> Completed </span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const company = ref({});
const statistics = ref({
  total_drives: 0,
  total_applications: 0,
});

const upcomingDrives = ref([]);

const closedDrives = ref([]);

const token = localStorage.getItem("token");

const headers = {
  Authorization: `Bearer ${token}`,
};

const viewApplications = (id) => {
  router.push(`/company/drive/${id}/applications`);
};

const completeDrive = async (id) => {
  try {
    const response = await fetch(
      `http://127.0.0.1:5000/api/company/drives/${id}/complete`,

      {
        method: "PUT",

        headers,
      },
    );

    const data = await response.json();

    alert(data.message);

    loadDrives();
  } catch (err) {
    console.log(err);
  }
};

const loadDashboard = async () => {
  const res = await fetch(
    "http://127.0.0.1:5000/api/company/dashboard",
    {
      headers,
    }
  );

  const data = await res.json();

  company.value = data.company;

  statistics.value = data.statistics;
};

const loadDrives = async () => {
  const res = await fetch("http://127.0.0.1:5000/api/company/drives", {
    headers,
  });

  const data = await res.json();

  upcomingDrives.value = data.filter((drive) => drive.status !== "completed");

  closedDrives.value = data.filter((drive) => drive.status === "completed");
};

const viewDrive = (id) => {
  alert("Drive ID : " + id);
};

const logout = () => {
  localStorage.removeItem("token");

  router.push("/company-login");
};

onMounted(() => {
  loadDashboard();

  loadDrives();
});
</script>

<style scoped>
body {
  background: #f5f5f5;
}

.dashboard {
  width: 80%;
  margin: auto;
  padding: 20px;
}

h1 {
  text-align: center;
  margin-bottom: 20px;
}

.card {
  background: white;
  padding: 20px;
  border: 1px solid #ccc;
}

.top {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.heading {
  display: flex;
  justify-content: space-between;
  margin: 20px 0;
}

table {
  width: 100%;
  border-collapse: collapse;
}

th,
td {
  border: 1px solid #ccc;
  padding: 10px;
  text-align: center;
}

th {
  background: #eeeeee;
}

button {
  padding: 6px 12px;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  margin-right: 5px;
}

.create {
  background: #28a745;
  color: white;
}

.view {
  background: #0d6efd;
  color: white;
}

.complete {
  background: #28a745;
  color: white;
}

.update {
  background: #ffc107;
}

.logout {
  background: #dc3545;
  color: white;
}

button:hover {
  opacity: 0.9;
}
</style>
