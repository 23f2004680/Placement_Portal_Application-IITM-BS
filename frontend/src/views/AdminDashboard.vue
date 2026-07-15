<template>
  <div class="container-fluid py-4">
    <div class="admin-header">
      <div class="d-flex justify-content-between align-items-center">
        <div>
          <h2 class="fw-bold mb-1">
            <i class="fas fa-gauge-high"></i>

            Admin Dashboard
          </h2>

          <p class="text-muted mb-0">
            Manage companies, students, placement drives and applications.
          </p>
        </div>

        <button class="btn btn-danger px-4" @click="logout">
          <i class="fas fa-right-from-bracket"></i>

          Logout
        </button>
      </div>
    </div>

    <ul class="nav nav-pills mb-4">
      <li class="nav-item">
        <button
          class="nav-link"
          :class="{ active: activeTab === 'dashboard' }"
          @click="activeTab = 'dashboard'"
        >
          <i class="fas fa-house"></i>

          Dashboard
        </button>
      </li>

      <li class="nav-item">
        <button
          class="nav-link"
          :class="{ active: activeTab === 'companies' }"
          @click="activeTab = 'companies'"
        >
          <i class="fas fa-building"></i>

          Companies
        </button>
      </li>

      <li class="nav-item">
        <button
          class="nav-link"
          :class="{ active: activeTab === 'students' }"
          @click="activeTab = 'students'"
        >
          <i class="fas fa-user-graduate"></i>

          Students
        </button>
      </li>

      <li class="nav-item">
        <button
          class="nav-link"
          :class="{ active: activeTab === 'drives' }"
          @click="activeTab = 'drives'"
        >
          <i class="fas fa-briefcase"></i>

          Drives
        </button>
      </li>
      <li class="nav-item">
        <button
          class="nav-link"
          :class="{ active: activeTab === 'applications' }"
          @click="activeTab = 'applications'"
        >
          <i class="fas fa-file-lines"></i>

          Applications
        </button>
      </li>
    </ul>

    <!-- Stats Cards -->
    <div v-if="activeTab === 'dashboard'" class="row g-4 mb-4">
      <div class="col-lg-3 col-md-6">
        <div class="card dashboard-card border-start border-primary border-5">
          <div class="card-body">
            <i class="fas fa-users"></i>

            <div class="card-number mt-3">
              {{ stats.students }}
            </div>

            <div class="card-title">Registered Students</div>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card dashboard-card border-start border-success border-5">
          <div class="card-body">
            <i class="fas fa-building"></i>

            <div class="card-number mt-3">
              {{ stats.companies }}
            </div>

            <div class="card-title">Companies</div>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card dashboard-card border-start border-warning border-5">
          <div class="card-body">
            <i class="fas fa-briefcase"></i>

            <div class="card-number mt-3">
              {{ stats.drives }}
            </div>

            <div class="card-title">Placement Drives</div>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card dashboard-card border-start border-danger border-5">
          <div class="card-body">
            <i class="fas fa-file-lines"></i>

            <div class="card-number mt-3">
              {{ stats.applications }}
            </div>

            <div class="card-title">Applications</div>
          </div>
        </div>
      </div>
    </div>

    <div v-if="activeTab === 'dashboard'" class="mt-4">
      <div class="card section-card">
        <div class="card-body text-center py-5">
          <i class="fas fa-chart-line fa-4x text-primary mb-4"></i>

          <h3 class="fw-bold">Welcome to the Placement Portal</h3>

          <p class="text-muted">
            Use the navigation above to manage companies, students, placement
            drives and applications.
          </p>
        </div>
      </div>
    </div>

    <div v-if="activeTab == 'companies'">
      <CompanyManagement @refresh-dashboard="loadDashboard" />
    </div>

    <div v-if="activeTab === 'students'">
      <StudentManagement @refresh-dashboard="loadDashboard" />
    </div>

    <div v-if="activeTab === 'drives'">
      <DriveManagement @refresh-dashboard="loadDashboard" />
    </div>

    <div v-if="activeTab === 'applications'">
      <ApplicationManagement @refresh-dashboard="loadDashboard" />
    </div>
  </div>
</template>

<script>
import CompanyManagement from "@/components/CompanyManagement.vue";
import StudentManagement from "@/components/StudentManagement.vue";
import DriveManagement from "@/components/DriveManagement.vue";
import ApplicationManagement from "@/components/ApplicationManagement.vue";

export default {
  name: "AdminDashboard",

  data() {
    return {
      loading: true,

      stats: {
        students: 0,
        companies: 0,
        drives: 0,
        applications: 0,
      },

      activeTab: "dashboard",
    };
  },

  async mounted() {
    await this.loadDashboard();
  },

  methods: {
    async loadDashboard() {
      const token = localStorage.getItem("token");

      if (!token) {
        console.log("No admin token found.");

        this.$router.push("/admin-login");

        return;
      }

      const response = await fetch(
        "http://127.0.0.1:5000/api/admin/dashboard",
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      if (response.status === 401 || response.status === 422) {
        localStorage.removeItem("token");
        localStorage.removeItem("role");

        this.$router.push("/admin-login");

        return;
      }

      const data = await response.json();

      this.stats = data;
    },

    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("role");

      this.$router.push("/admin-login");
    },

    async searchCompanies() {
      if (!this.searchCompany.trim()) {
        this.loadCompanies();
        return;
      }

      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/company/search?keyword=${this.searchCompany}`,

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.companies = await response.json();
    },
    async fetchPendingCompanies() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://localhost:5000/api/admin/pending-companies",
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.pendingCompanies = await response.json();
    },
    async fetchApprovedCompanies() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://localhost:5000/api/admin/companies",
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.approvedCompanies = await response.json();
    },
  },

  components: {
    CompanyManagement,
    StudentManagement,
    DriveManagement,
    ApplicationManagement,
  },
};
</script>
