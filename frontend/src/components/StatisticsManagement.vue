<template>
  <div>
    <div class="row">
      <div class="col-md-3 mb-3">
        <div class="card text-center shadow">
          <div class="card-body">
            <h5>Students</h5>

            <h2>{{ stats.total_students }}</h2>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="card text-center shadow">
          <div class="card-body">
            <h5>Selected</h5>

            <h2>{{ stats.selected_students }}</h2>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="card text-center shadow">
          <div class="card-body">
            <h5>Rejected</h5>

            <h2>{{ stats.rejected_students }}</h2>
          </div>
        </div>
      </div>

      <div class="col-md-3 mb-3">
        <div class="card text-center shadow">
          <div class="card-body">
            <h5>Placement %</h5>

            <h2>{{ stats.placement_percentage }}%</h2>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      stats: {},
    };
  },

  mounted() {
    this.loadStatistics();
  },

  methods: {
    async loadStatistics() {
      const token = localStorage.getItem("token");

      const response = await fetch(
        "http://127.0.0.1:5000/api/admin/statistics",

        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        },
      );

      this.stats = await response.json();
    },
  },
};
</script>
