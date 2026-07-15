<template>
  <div
    class="container vh-100 d-flex justify-content-center align-items-center"
  >
    <div class="card shadow" style="max-width: 600px; width: 100%">
      <div class="card-header text-center bg-primary text-white">
        <h3 class="mb-0">Welcome to the Placement Portal</h3>
      </div>

      <div class="card-body text-center">
        <h5 class="card-title mb-4">Please select your role to proceed</h5>

        <div class="d-flex justify-content-center gap-3">
          <router-link to="/admin-login" class="btn btn-primary">
            Admin
          </router-link>

          <router-link to="/student-login" class="btn btn-success">
            Student
          </router-link>

          <router-link to="/company-login" class="btn btn-warning text-dark">
            Company
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "HomeView",
};
</script>

<style>
.card {
  border-radius: 12px;
}

.btn {
  min-width: 120px;
}
</style>
