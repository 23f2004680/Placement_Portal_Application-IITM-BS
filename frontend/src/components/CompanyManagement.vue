<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mt-5 mb-4">
      <div>
        <h3 class="fw-bold mb-1">
          <i class="fas fa-building text-success me-2"></i>

          Company Management
        </h3>

        <small class="text-muted">
          Manage company registrations and approvals
        </small>
      </div>

      <div class="col-lg-3 col-md-4">
        <div class="input-group">
          <span class="input-group-text">
            <i class="fas fa-magnifying-glass"></i>
          </span>

          <input
            v-model="search"
            class="form-control"
            placeholder="Search company..."
          />
        </div>
      </div>
    </div>
    <div class="row g-4 mb-5">
      <div class="col-md-4">
        <div class="card dashboard-card border-start border-warning border-5">
          <div class="card-body">
            <i class="fas fa-clock text-warning fa-2x"></i>

            <h2 class="mt-3">
              {{ pendingCompanies.length }}
            </h2>

            <p class="text-muted mb-0">Pending Approvals</p>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card dashboard-card border-start border-success border-5">
          <div class="card-body">
            <i class="fas fa-circle-check text-success fa-2x"></i>

            <h2 class="mt-3">
              {{ approvedCompanies.filter((c) => c.active).length }}
            </h2>

            <p class="text-muted mb-0">Registered Companies</p>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card dashboard-card border-start border-danger border-5">
          <div class="card-body">
            <i class="fas fa-ban text-danger fa-2x"></i>

            <h2 class="mt-3">
              {{ approvedCompanies.filter((c) => !c.active).length }}
            </h2>

            <p class="text-muted mb-0">Blacklisted</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Pending Companies -->
    <div class="card section-card mb-5">
      <div class="card-header bg-warning text-dark">
        <h5 class="mb-0">Pending Company Approvals</h5>
      </div>

      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Name</th>
              <th>Email</th>
              <th>Website</th>
              <th>HR</th>
              <th>Status</th>
              <th style="width: 170px" class="text-center">Action</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="company in filteredPendingCompanies" :key="company.id">
              <td>{{ company.name }}</td>
              <td>{{ company.email }}</td>
              <td>{{ company.website }}</td>
              <td>{{ company.hr_name }}</td>

              <td>
                <span class="badge bg-warning text-dark">
                  <i class="fas fa-clock me-1"></i>

                  Pending
                </span>
              </td>

              <td class="text-center">
                <div class="d-grid gap-2">
                  <button
                    class="btn btn-success btn-sm"
                    @click="approveCompany(company.id)"
                  >
                    <i class="fas fa-check me-1"></i>
                    Approve
                  </button>

                  <button
                    class="btn btn-outline-danger btn-sm"
                    @click="rejectCompany(company.id)"
                  >
                    <i class="fas fa-xmark me-1"></i>
                    Reject
                  </button>
                </div>
              </td>
            </tr>

            <tr v-if="filteredPendingCompanies.length === 0">
              <td colspan="6" class="text-center">No Pending Companies</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Approved Companies -->
    <div class="card section-card">
      <div class="card-header bg-success text-white">
        <h5 class="mb-0">Registered Companies</h5>
      </div>

      <table class="table table-hover align-middle mb-0">
        <thead class="table-light">
          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Website</th>
            <th>Status</th>
            <th width="150">Action</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="company in filteredApprovedCompanies" :key="company.id">
            <td>{{ company.name }}</td>
            <td>{{ company.email }}</td>
            <td>{{ company.website }}</td>

            <td>
              <span
                class="badge"
                :class="company.active ? 'bg-success' : 'bg-danger'"
              >
                {{ company.active ? "Approved" : "Blocked" }}
              </span>
            </td>

            <td>
              <button
                v-if="company.active"
                class="btn btn-danger btn-sm"
                @click="blockCompany(company.id)"
              >
                <i class="fas fa-ban me-1"></i>

                Block
              </button>

              <button
                v-else
                class="btn btn-primary btn-sm"
                @click="restoreCompany(company.id)"
              >
                <i class="fas fa-rotate-right me-1"></i>
                Restore
              </button>
            </td>
          </tr>

          <tr v-if="filteredApprovedCompanies.length === 0">
            <td colspan="5" class="text-center">No Approved Companies</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
export default {
  name: "CompanyManagement",

  data() {
    return {
      pendingCompanies: [],
      approvedCompanies: [],
      search: "",
    };
  },

  computed: {
    filteredPendingCompanies() {
      return this.pendingCompanies.filter(
        (company) =>
          company.name.toLowerCase().includes(this.search.toLowerCase()) ||
          company.email.toLowerCase().includes(this.search.toLowerCase()),
      );
    },

    filteredApprovedCompanies() {
      return this.approvedCompanies.filter(
        (company) =>
          company.name.toLowerCase().includes(this.search.toLowerCase()) ||
          company.email.toLowerCase().includes(this.search.toLowerCase()),
      );
    },
  },

  mounted() {
    this.loadData();
  },

  methods: {
    async loadData() {
      await Promise.all([
        this.fetchPendingCompanies(),

        this.fetchApprovedCompanies(),
      ]);
    },

    async fetchPendingCompanies() {
      const token = localStorage.getItem("token");

      try {
        const response = await fetch(
          "http://127.0.0.1:5000/api/admin/pending-companies",
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        );

        if (!response.ok) {
          const err = await response.json();

          console.error(err);

          this.pendingCompanies = [];

          return;
        }

        const data = await response.json();

        this.pendingCompanies = Array.isArray(data) ? data : [];
      } catch (error) {
        console.error(error);

        this.pendingCompanies = [];
      }
    },

    async fetchApprovedCompanies() {
      const token = localStorage.getItem("token");

      try {
        const response = await fetch(
          "http://127.0.0.1:5000/api/admin/companies",
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        );

        if (!response.ok) {
          console.error("Error:", await response.text());
          this.approvedCompanies = [];
          return;
        }

        const data = await response.json();

        console.log("Approved Companies:", data);

        // Ensure it is always an array
        this.approvedCompanies = Array.isArray(data) ? data : [];
      } catch (error) {
        console.error("Failed to fetch approved companies:", error);

        this.approvedCompanies = [];
      }
    },

    async approveCompany(id) {
      const token = localStorage.getItem("token");

      await fetch(`http://127.0.0.1:5000/api/admin/company/${id}/approve`, {
        method: "PUT",
        headers: {
          Authorization: `Bearer ${token}`,
        },
      });

      await this.loadData();

      this.$emit("refresh-dashboard");
    },

    async rejectCompany(id) {
      const token = localStorage.getItem("token");

      const response = await fetch(
        `http://127.0.0.1:5000/api/admin/company/${id}/reject`,

        {
          method: "PUT",
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      if (!response.ok) {
        console.error(await response.json());

        return;
      }

      await this.loadData();

      this.$emit("refresh-dashboard");
    },

    async blockCompany(id) {
      const token = localStorage.getItem("token");

      await fetch(
        `http://127.0.0.1:5000/api/admin/company/${id}/block`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      await this.loadData();

      this.$emit("refresh-dashboard");
    },

    async restoreCompany(id) {
      const token = localStorage.getItem("token");

      await fetch(
        `http://127.0.0.1:5000/api/admin/company/${id}/restore`,

        {
          method: "PUT",

          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      await this.loadData();

      this.$emit("refresh-dashboard");
    },
  },
};
</script>
