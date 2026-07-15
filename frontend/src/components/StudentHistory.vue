<template>
  <div class="container">
    <div class="card">
      <div class="header">
        <h2>Student Application History</h2>

        <button @click="goBack">Back</button>
      </div>

      <hr />

      <p>
        <strong>Student Name :</strong>

        {{ studentName }}
      </p>

      <p>
        <strong>Department :</strong>

        {{ branch }}
      </p>

      <table>
        <thead>
          <tr>
            <th>Sr No.</th>

            <th>Drive</th>

            <th>Company</th>

            <th>Job Title</th>

            <th>Status</th>

            <th>Remark</th>
          </tr>
        </thead>

        <tbody>
          <tr v-for="(item, index) in history" :key="item.application_id">
            <td>{{ index + 1 }}</td>

            <td>{{ item.drive_name }}</td>

            <td>{{ item.company }}</td>

            <td>{{ item.job_title }}</td>

            <td>{{ item.status }}</td>

            <td>{{ item.remark }}</td>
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

const history = ref([]);

const studentName = ref("");

const branch = ref("");

const token = localStorage.getItem("token");

const loadHistory = async () => {
  const response = await fetch(
    "http://127.0.0.1:5000/api/student/applications",

    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
  );

  const data = await response.json();

history.value = data;

// Load student details separately
const studentResponse = await fetch(
  "http://127.0.0.1:5000/api/student/dashboard",
  {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  }
);

if (studentResponse.ok) {
  const student = await studentResponse.json();

  studentName.value = student.name;
  branch.value = student.branch;
}
};

const goBack = () => {
  router.push("/student-dashboard");
};

onMounted(() => {
  loadHistory();
});
</script>

<style scoped>
body {
  background: #f5f5f5;
}

.container {
  display: flex;

  justify-content: center;

  margin-top: 40px;
}

.card {
  width: 900px;

  background: white;

  padding: 20px;

  border: 1px solid #ccc;
}

.header {
  display: flex;

  justify-content: space-between;

  align-items: center;
}

button {
  background: #0d6efd;

  color: white;

  border: none;

  padding: 8px 15px;

  border-radius: 5px;

  cursor: pointer;
}

table {
  width: 100%;

  margin-top: 20px;

  border-collapse: collapse;
}

th,
td {
  border: 1px solid #ccc;

  padding: 10px;

  text-align: center;
}

th {
  background: #f2f2f2;
}
</style>
