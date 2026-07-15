<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mt-5 mb-4">
      <div>
        <h3 class="fw-bold mb-1">
          <i class="fas fa-briefcase text-warning me-2"></i>

          Placement Drives
        </h3>

        <small class="text-muted">
          Manage placement drives and approvals
        </small>
      </div>

      <div style="width: 400px">
        <div class="input-group">
          <span class="input-group-text">
            <i class="fas fa-magnifying-glass"></i>
          </span>

          <input
            v-model="search"
            class="form-control"
            placeholder="Search drive..."
          />
        </div>
      </div>
    </div>
    <div class="card section-card mb-5">
      <div class="card-header bg-warning">
        <h5 class="mb-0">Pending Drive Requests</h5>
      </div>

      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Drive Name</th>
              <th>Company Name</th>
              <th>Job Title</th>
              <th>Location</th>
              <th>Job Description</th>
              <th>Salary</th>
              <th>Deadline</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="drive in drives" :key="drive.id">
              <td>{{ drive.drive_name }}</td>
              <td class="fw-bold">{{ drive.company }}</td>
              <td>{{ drive.job_title }}</td>
              <td>{{ drive.location }}</td>

              <td class="text-truncate" style="max-width: 300px">
                {{ drive.job_description }}
              </td>
              <td>₹ {{ drive.salary }} LPA</td>

              <td>
                <i class="fas fa-calendar-days me-1"></i> {{ drive.deadline }}
              </td>
              <td>{{ drive.status }}</td>

              <td>
                <button
                  v-if="drive.status === 'pending'"
                  class="btn btn-success btn-sm me-2"
                  @click="approveDrive(drive.id)"
                >
                  <i class="fas fa-check"></i>
                  Approve
                </button>

                <button
                  v-if="drive.status === 'pending'"
                  class="btn btn-danger btn-sm me-2"
                  @click="rejectDrive(drive.id)"
                >
                  <i class="fas fa-xmark"></i>

                  Reject
                </button>

                <button
                  v-if="drive.status === 'approved'"
                  class="btn btn-warning btn-sm"
                  @click="completeDrive(drive.id)"
                >
                  Complete
                </button>

                <span
                  v-if="drive.status === 'completed'"
                  class="badge bg-success"
                  ><i class="fas fa-flag-checkered"></i>
                  Completed
                </span>

                <span
                  v-if="drive.status === 'rejected'"
                  class="badge bg-danger"
                >
                  Rejected
                </span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "DriveManagement",

  data() {
    return {
      drives: [],
    };
  },

  mounted() {
    this.loadDrives();
  },

  methods: {
    async loadDrives() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://127.0.0.1:5000/api/admin/drives",

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.drives = await response.json();
    },

    async approveDrive(id) {
      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/drives/${id}/approve`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      if (!response.ok) {
        console.error(await response.text());

        return;
      }

      await this.loadDrives();

      this.$emit("refresh-dashboard");
    },

    async rejectDrive(id) {
      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/drives/${id}/reject`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      if (!response.ok) {
        console.error(await response.text());

        return;
      }

      await this.loadDrives();

      this.$emit("refresh-dashboard");
    },

    async completeDrive(id) {
      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/drives/${id}/complete`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      if (!response.ok) {
        console.error(await response.text());

        return;
      }

      await this.loadDrives();

      this.$emit("refresh-dashboard");
    },
  },
};
</script>
