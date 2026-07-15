<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mt-5 mb-4">
      <div>
        <h3 class="fw-bold mb-1">
          <i class="fas fa-user-graduate text-primary me-2"></i>

          Student Management
        </h3>

        <small class="text-muted">
          Manage registered students and blacklist/restore access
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
            placeholder="Search student..."
          />
        </div>
      </div>
    </div>
    <div class="row g-4 mb-5">
      <!-- Registered -->

      <div class="col-lg-4">
        <div class="card dashboard-card border-start border-primary border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>{{ students.length }}</h2>

                <p class="text-muted mb-0">Registered Students</p>
              </div>

              <i class="fas fa-user-graduate fa-3x text-primary"></i>
            </div>
          </div>
        </div>
      </div>

      <!-- Blacklisted -->

      <div class="col-lg-4">
        <div class="card dashboard-card border-start border-danger border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>
                  {{
                    students.filter((s) => s.status === "blacklisted").length
                  }}
                </h2>

                <p class="text-muted mb-0">Blacklisted</p>
              </div>

              <i class="fas fa-ban fa-3x text-danger"></i>
            </div>
          </div>
        </div>
      </div>

      <!-- Placement Ready -->

      <div class="col-lg-4">
        <div class="card dashboard-card border-start border-success border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>
                  {{ students.filter((s) => s.cgpa >= 8).length }}
                </h2>

                <p class="text-muted mb-0">CGPA ≥ 8</p>
              </div>

              <i class="fas fa-award fa-3x text-success"></i>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="card section-card">
      <div class="card-header bg-primary text-white">
        <h5 class="mb-0">Student List</h5>
      </div>
      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Name</th>
              <th>Roll No</th>
              <th>Branch</th>
              <th>CGPA</th>
              <th>Resume</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>

          <tbody>
            <tr v-if="students.length === 0">
              <td colspan="7">
                <div class="empty-state">
                  <i class="fas fa-user-slash fa-4x mb-3 text-secondary"></i>

                  <h5>No Students Found</h5>

                  <p>No student matches your search.</p>
                </div>
              </td>
            </tr>
            <tr v-for="student in students" :key="student.id">
              <td>{{ student.name }}</td>
              <td>{{ student.roll_no }}</td>
              <td>{{ student.branch }}</td>
              <td>{{ student.cgpa }}</td>
              <td>
                <a
                  :href="student.resume"
                  target="_blank"
                  class="btn btn-outline-secondary btn-sm"
                >
                  <i class="fas fa-file-pdf me-1"></i>

                  View
                </a>
              </td>
              <td>
                <span
                  class="badge"
                  :class="
                    student.status === 'blacklisted'
                      ? 'bg-danger'
                      : 'bg-success'
                  "
                >
                  {{ student.status }}
                </span>
              </td>

              <td>
                <button
                  v-if="student.status != 'blacklisted'"
                  class="btn btn-danger btn-sm w-100"
                  @click="blockStudent(student.id)"
                >
                  <i class="fas fa-ban me-1"></i>

                  Blacklist
                </button>

                <button
                  v-else
                  class="btn btn-primary btn-sm w-100"
                  @click="restoreStudent(student.id)"
                >
                  <i class="fas fa-rotate-right me-1"></i>

                  Restore
                </button>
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
  name: "StudentManagement",

  data() {
    return {
      students: [],

      searchStudent: "",
    };
  },

  mounted() {
    this.loadStudents();
  },

  methods: {
    async loadStudents() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://127.0.0.1:5000/api/admin/students",

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.students = await response.json();
    },

    async searchStudents() {
      if (!this.searchStudent.trim()) {
        this.loadStudents();

        return;
      }

      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/student/search?keyword=${this.searchStudent}`,

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.students = await response.json();
    },

    async blockStudent(id) {
      const token = localStorage.getItem("token");

      await fetch(
        `http://127.0.0.1:5000/api/admin/student/${id}/block`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      await this.loadStudents();

      this.$emit("refresh-dashboard");
    },

    async restoreStudent(id) {
      const token = localStorage.getItem("token");

      await fetch(
        `http://127.0.0.1:5000/api/admin/student/${id}/restore`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      await this.loadStudents();

      this.$emit("refresh-dashboard");
    },
  },
};
</script>
