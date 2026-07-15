<template>
  <div class="container mt-4">
    <div class="card shadow">
      <div class="card-body">
        <h2>Update Applications for the Drive</h2>

        <h5 class="text-muted mb-4">Job Title: {{ drive.job_title }}</h5>

        <h5>Received Applications</h5>

        <div
          class="table-responsive"
          style="max-height: 450px; overflow-y: auto"
        >
          <table class="table table-bordered table-hover">
            <thead class="table-light">
              <tr>
                <th>Student</th>

                <th>Branch</th>

                <th>CGPA</th>

                <th>Status</th>

                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="application in applications"
                :key="application.application_id"
              >
                <td>{{ application.student_name }}</td>

                <td>{{ application.branch }}</td>

                <td>{{ application.cgpa }}</td>

                <td>
                  <span class="badge" :class="badgeColor(application.status)">
                    {{ application.status }}
                  </span>
                </td>

                <td>
                  <button
                    class="btn btn-primary btn-sm me-2"
                    @click="viewApplication(application)"
                  >
                    View Details
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="text-end mt-3">
          <button
            class="btn btn-secondary"
            @click="$router.push('/company-dashboard')"
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    </div>

    <div
      v-if="showModal"
      class="modal fade show"
      style="display: block; background: rgba(0, 0, 0, 0.5)"
    >
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Application Details</h5>

            <button class="btn-close" @click="closeModal"></button>
          </div>

          <div class="modal-body">
            <p>
              <strong>Student :</strong>

              {{ selectedApplication.student_name }}
            </p>
            <p>
              <strong>Email :</strong>

              {{ selectedApplication.email }}
            </p>

            <p>
              <strong>Phone :</strong>

              {{ selectedApplication.phone }}
            </p>

            <p>
              <strong>Roll No :</strong>

              {{ selectedApplication.roll_no }}
            </p>

            <p>
              <strong>LinkedIn :</strong>

              {{ selectedApplication.linkedin }}
            </p>

            <p>
              <strong>Branch :</strong>

              {{ selectedApplication.branch }}
            </p>

            <p>
              <strong>CGPA :</strong>

              {{ selectedApplication.cgpa }}
            </p>
            <p>
              <strong>Resume :</strong>

              <a
                v-if="selectedApplication.resume"
                :href="`http://127.0.0.1:5000/${selectedApplication.resume}`"
                target="_blank"
                class="btn btn-sm btn-outline-primary ms-2"
              >
                View Resume
              </a>

              <span v-else class="text-danger"> Resume Not Uploaded </span>
            </p>

            <span class="badge" :class="badgeColor(selectedApplication.status)">
              {{ selectedApplication.status }}
            </span>
          </div>

          <div class="modal-footer">
            <button
              class="btn btn-warning"
              @click="
                updateStatus(selectedApplication.application_id, 'Shortlisted')
              "
            >
              Shortlist
            </button>

            <button
              class="btn btn-danger"
              @click="
                updateStatus(selectedApplication.application_id, 'Rejected')
              "
            >
              Reject
            </button>

            <button
              class="btn btn-success"
              @click="
                updateStatus(selectedApplication.application_id, 'Selected')
              "
            >
              Select
            </button>
          </div>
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

const drive = ref({});
const applications = ref([]);

const selectedApplication = ref(null);
const showModal = ref(false);

const token = localStorage.getItem("token");

const loadData = async () => {
  // Load Drive Details
  const driveRes = await fetch(
    `http://127.0.0.1:5000/api/drives/${route.params.driveId}`,
    {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    },
  );

  drive.value = await driveRes.json();

  // Load Applications
  const appRes = await fetch("http://127.0.0.1:5000/api/company/applications", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  const data = await appRes.json();

  applications.value = data.filter(
    (app) => app.drive_id == route.params.driveId,
  );
};

const badgeColor = (status) => {
  switch (status) {
    case "Applied":
      return "bg-primary";

    case "Shortlisted":
      return "bg-warning text-dark";

    case "Selected":
      return "bg-success";

    case "Rejected":
      return "bg-danger";

    default:
      return "bg-secondary";
  }
};

const viewApplication = (application) => {
  selectedApplication.value = application;

  showModal.value = true;
};

const closeModal = () => {
  showModal.value = false;
};

const updateStatus = async (applicationId, status) => {
  try {
    const response = await fetch(
      `http://127.0.0.1:5000/api/company/applications/${applicationId}/status`,

      {
        method: "PUT",

        headers: {
          Authorization: `Bearer ${token}`,

          "Content-Type": "application/json",
        },

        body: JSON.stringify({
          status: status,
        }),
      },
    );

    const data = await response.json();

    alert(data.message);

    closeModal();

    loadData();
  } catch (err) {
    console.log(err);
  }
};

const saveChanges = () => {
  router.push("/company-dashboard");
};

onMounted(loadData);
</script>
