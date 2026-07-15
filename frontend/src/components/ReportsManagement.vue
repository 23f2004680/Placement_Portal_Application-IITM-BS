<template>
  <div>
    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Student</th>

          <th>Company</th>

          <th>Drive</th>

          <th>Status</th>

          <th>Date</th>
        </tr>
      </thead>

      <tbody>
        <tr v-for="report in reports" :key="report.roll_no">
          <td>{{ report.student }}</td>

          <td>{{ report.company }}</td>

          <td>{{ report.drive }}</td>

          <td>{{ report.status }}</td>

          <td>{{ report.applied_on }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
export default {
  data() {
    return {
      reports: [],
    };
  },

  mounted() {
    this.loadReports();
  },

  methods: {
    async loadReports() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://127.0.0.1:5000/api/admin/reports",

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.reports = await response.json();
    },
  },
};
</script>
