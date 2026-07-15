<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mt-5 mb-4">
      <div>
        <h3 class="fw-bold">
          <i class="fas fa-file-signature text-danger me-2"></i>

          Application Management
        </h3>

        <small class="text-muted">
          View and monitor all placement applications
        </small>
      </div>

      <div style="width: 400px">
        <div class="input-group">
          <span class="input-group-text">
            <i class="fas fa-search"></i>
          </span>

          <input
            v-model="search"
            class="form-control"
            placeholder="Search application..."
          />
        </div>
      </div>
    </div>
    <div class="row g-4 mb-5">
      <div class="col-lg-3">
        <div class="card dashboard-card border-start border-primary border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>{{ filteredApplications.length }}</h2>

                <p>Total Applications</p>
              </div>

              <i class="fas fa-file-alt fa-3x text-primary"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-3">
        <div class="card dashboard-card border-start border-warning border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>{{ appliedCount }}</h2>
                <p>Applied</p>
              </div>

              <i class="fas fa-paper-plane fa-3x text-warning"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-3">
        <div class="card dashboard-card border-start border-success border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>{{ selectedCount }}</h2>
                <p>Selected</p>
              </div>

              <i class="fas fa-circle-check fa-3x text-success"></i>
            </div>
          </div>
        </div>
      </div>

      <div class="col-lg-3">
        <div class="card dashboard-card border-start border-danger border-5">
          <div class="card-body">
            <div class="d-flex justify-content-between">
              <div>
                <h2>{{ rejectedCount }}</h2>
                <p>Rejected</p>
              </div>

              <i class="fas fa-circle-xmark fa-3x text-danger"></i>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div class="row mb-4">
      <div class="col-md-4">
        <select class="form-select" v-model="statusFilter">
          <option value="">All Status</option>

          <option>Applied</option>

          <option>Selected</option>

          <option>Rejected</option>

          <option>Shortlisted</option>
        </select>
      </div>

      <div class="col-md-4">
        <select class="form-select" v-model="companyFilter">
          <option value="">All Companies</option>

          <option v-for="company in companies" :key="company.id">
            {{ company.name }}
          </option>
        </select>
      </div>

      <div class="col-md-4">
        <select class="form-select" v-model="branchFilter">
          <option value="">All Branches</option>

          <option>CSE</option>

          <option>IT</option>

          <option>ECE</option>

          <option>EEE</option>
        </select>
      </div>
    </div>

    <table class="table table-hover align-middle">
      <thead class="table-light">
        <tr>
          <th>Student Name</th>
          <th>Company Name</th>
          <th>Drive</th>
          <th>Resume</th>
          <th>Status</th>
          
        
        </tr>
      </thead>

      <tbody>
        <tr
          v-for="application in filteredApplications"
          :key="application.application_id"
        >
          <!-- Student -->
          <td>
            <div class="fw-bold">
              {{ application.student }}
            </div>
          </td>

          <!-- Company -->
          <td>
            {{ application.company }}
          </td>

          <!-- Drive -->
          <td>
            <div class="fw-bold">
              {{ application.drive }}
            </div>

            <small class="text-muted">
              {{ application.job_title }}
            </small>
          </td>

          <!-- Resume -->
          <td>
            <a
  v-if="application.resume"
  :href="`http://127.0.0.1:5000/${application.resume}`"
  target="_blank"
  class="btn btn-outline-secondary btn-sm"
>
  <i class="fas fa-file-pdf me-1"></i>
  Resume
</a>

<span v-else class="text-muted">
  No Resume
</span>
          </td>

          <!-- Status -->
          <td>
            <span class="badge" :class="statusClass(application.status)">
              {{ application.status }}
            </span>
          </td>

          <!-- Applied On -->
          <!-- <td>
            {{ application.applied_on }}
          </td> -->

          <!-- Action -->
          <!-- <td>
            <button
              class="btn btn-outline-primary btn-sm"
              @click="viewApplication(application.application_id)"
            >
              <i class="fas fa-eye me-1"></i>
              View
            </button>
          </td> -->
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
export default {
  name: "ApplicationManagement",

  data() {
  return {
    applications: [],
    companies: [],
    search: "",
    statusFilter: "",
    companyFilter: "",
    branchFilter: "",
  };
},

  mounted() {
    this.loadApplications();
  },

  computed: {
    filteredApplications() {
      return this.applications.filter((application) => {
        const matchesSearch =
          !this.search ||
          application.student_name
            ?.toLowerCase()
            .includes(this.search.toLowerCase()) ||
          application.company_name
            ?.toLowerCase()
            .includes(this.search.toLowerCase()) ||
          application.drive_name
            ?.toLowerCase()
            .includes(this.search.toLowerCase());

        const matchesStatus =
          !this.statusFilter || application.status === this.statusFilter;

        const matchesCompany =
          !this.companyFilter ||
          application.company_name === this.companyFilter;

        const matchesBranch =
          !this.branchFilter || application.branch === this.branchFilter;

        return (
          matchesSearch && matchesStatus && matchesCompany && matchesBranch
        );
      });
    },

    appliedCount() {
      return this.applications.filter((a) => a.status === "Applied").length;
    },

    selectedCount() {
      return this.applications.filter((a) => a.status === "Selected").length;
    },

    rejectedCount() {
      return this.applications.filter((a) => a.status === "Rejected").length;
    },
  },

  methods: {
    formatDate(date) {
      if (!date) return "-";
      return new Date(date).toLocaleDateString();
    },
    viewApplication(id) {
      this.$router.push(`/admin/application/${id}`);
    },

    async loadApplications() {
  try {
    const response = await fetch("http://127.0.0.1:5000/api/admin/applications", {
      headers: {
        Authorization: `Bearer ${localStorage.getItem("token")}`,
      },
    });

    if (!response.ok) {
      throw new Error("Failed to fetch applications");
    }

    const data = await response.json();

    // ===== DEBUG =====
    console.log("========== Applications API ==========");
    console.table(data);
    console.log(data);
    console.log("======================================");
    // =================

    this.applications = data;

    // Populate company filter dropdown
    this.companies = [
      ...new Set(
        data
          .map((app) => app.company_name)
          .filter((company) => company)
      ),
    ];

    // Populate branch filter dropdown
    this.branches = [
      ...new Set(
        data
          .map((app) => app.branch)
          .filter((branch) => branch)
      ),
    ];
  } catch (error) {
    console.error("Error loading applications:", error);
    this.applications = [];
    this.companies = [];
    this.branches = [];
  }
},
statusClass(status) {
  switch (status) {
    case "Applied":
      return "bg-primary";

    case "Selected":
      return "bg-success";

    case "Rejected":
      return "bg-danger";

    case "Under Review":
      return "bg-warning text-dark";

    case "Interview Scheduled":
      return "bg-info text-dark";

    default:
      return "bg-secondary";
  }
},
  },
};
</script>
