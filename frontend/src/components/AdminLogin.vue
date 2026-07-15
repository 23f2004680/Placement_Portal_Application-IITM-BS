<template>
  <div
    class="container vh-100 d-flex justify-content-center align-items-center"
  >
    <div class="card shadow p-4" style="width: 400px">
      <div class="text-center mb-4">
        <h2 class="text-primary">Admin Login</h2>
        <p class="text-muted">Login to access the Admin Dashboard</p>
      </div>

      <form @submit.prevent="loginAdmin">
        <div class="mb-3">
          <label class="form-label">Email</label>
          <input
            type="email"
            class="form-control"
            id="email"
            v-model="email"
            placeholder="Enter your email"
            required
          />
        </div>

        <div class="mb-4">
          <label class="form-label">Password</label>
          <input
            type="password"
            class="form-control"
            id="password"
            v-model="password"
            placeholder="Enter your password"
            required
          />
        </div>

        <button type="submit" class="btn btn-primary w-100">Login</button>
      </form>

      <div class="text-center mt-3">
        <router-link to="/" class="text-decoration-none">
          ← Back to Home
        </router-link>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "AdminLogin",

  data() {
    return {
      email: "",
      password: "",
    };
  },

  methods: {
    async loginAdmin() {
      try {
        const response = await fetch("/api/login", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            email: this.email,
            password: this.password,
          }),
        });

        const result = await response.json();
        console.log("Login Response:", result);
        console.log("Token from backend:", result.token);

        if (response.ok) {
          localStorage.setItem("token", result.token);
          console.log("Saved Token:", localStorage.getItem("token"));
          localStorage.setItem("role", result.role);

          alert(result.message);

          this.$router.push("/admin-dashboard"); // Navigate to the admin dashboard after successful login
        } else {
          alert(result.message);
        }
      } catch (err) {
        console.error(err);
        alert("Unable to connect to the server.");
      }
    },
  },
};
</script>

<style scoped>
.card {
  border-radius: 15px;
}

.form-control {
  height: 45px;
}

.btn {
  height: 45px;
  font-size: 18px;
}
</style>
