<template>
  <div class="signup-container">
    <div class="signup-card">
      <h2>Company Registration</h2>

      <form @submit.prevent="register">
        <div class="form-group">
          <label>Company Name</label>
          <input
            type="text"
            v-model="company.name"
            placeholder="Enter company name"
            required
          />
        </div>

        <div class="form-group">
          <label>Email</label>
          <input
            type="email"
            v-model="company.email"
            placeholder="Enter company email"
            required
          />
        </div>

        <div class="form-group">
          <label>Password</label>
          <input
            type="password"
            v-model="company.password"
            placeholder="Enter password"
            required
          />
        </div>

        <div class="form-group">
          <label>Website</label>
          <input
            type="url"
            v-model="company.website"
            placeholder="https://example.com"
            required
          />
        </div>

        <div class="form-group">
          <label>HR Name</label>
          <input
            type="text"
            v-model="company.hr_name"
            placeholder="Enter HR name"
            required
          />
        </div>

        <div class="form-group">
          <label>HR Contact</label>
          <input
            type="text"
            v-model="company.hr_contact"
            placeholder="Enter contact number"
            required
          />
        </div>

        <div class="form-group">
          <label>Description</label>
          <textarea
            rows="3"
            v-model="company.desc"
            placeholder="About your company"
            required
          ></textarea>
        </div>

        <button type="submit">Register</button>

        <p class="login-link">
          Already have an account?
          <RouterLink to="/company-login"> Login </RouterLink>
        </p>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const company = reactive({
  name: "",
  email: "",
  password: "",
  website: "",
  hr_name: "",
  hr_contact: "",
  desc: "",
});

const register = async () => {
  try {
    const response = await fetch("http://127.0.0.1:5000/api/company/signup", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(company),
    });

    const data = await response.json();

    if (response.ok) {
      alert(data.message);
      router.push("/company-login");
    } else {
      alert(data.message);
    }
  } catch (error) {
    console.error(error);
    alert("Server Error");
  }
};
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
  font-family: Arial, sans-serif;
}

.signup-container {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: #f5f5f5;
  padding: 20px;
}

.signup-card {
  width: 450px;
  background: white;
  padding: 30px;
  border-radius: 10px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
}

h2 {
  text-align: center;
  margin-bottom: 20px;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
}

input,
textarea {
  width: 100%;
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 5px;
}

textarea {
  resize: none;
}

button {
  width: 100%;
  padding: 12px;
  background: #0d6efd;
  color: white;
  border: none;
  border-radius: 5px;
  font-size: 16px;
  cursor: pointer;
}

button:hover {
  background: #0b5ed7;
}

.login-link {
  margin-top: 15px;
  text-align: center;
}

.login-link a {
  text-decoration: none;
  color: #0d6efd;
}
</style>
