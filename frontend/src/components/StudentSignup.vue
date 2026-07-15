<template>
  <div class="signup-container">
    <div class="signup-card">
      <h2>Student Registration</h2>

      <form @submit.prevent="register">

        <div class="form-group">
          <label>User ID</label>
          <input
            type="text"
            v-model="student.user_id"
            placeholder="Enter User ID"
            required
          />
        </div>

        <div class="form-group">
          <label>Full Name</label>
          <input
            type="text"
            v-model="student.full_name"
            placeholder="Enter Full Name"
            required
          />
        </div>

        <div class="form-group">
          <label>Roll Number</label>
          <input
            type="text"
            v-model="student.roll_no"
            placeholder="Enter Roll Number"
            required
          />
        </div>

        <div class="form-group">
          <label>Branch</label>
          <select v-model="student.branch" required>
            <option disabled value="">Select Branch</option>
            <option>CSE</option>
            <option>IT</option>
            <option>ECE</option>
            <option>EEE</option>
            <option>ME</option>
            <option>CE</option>
          </select>
        </div>

        <div class="form-group">
          <label>CGPA</label>
          <input
            type="number"
            step="0.01"
            min="0"
            max="10"
            v-model="student.cgpa"
            placeholder="Enter CGPA"
            required
          />
        </div>

        <div class="form-group">
          <label>Passout Year</label>
          <input
            type="number"
            v-model="student.passout_year"
            placeholder="2027"
            required
          />
        </div>

        <div class="form-group">
          <label>Email</label>
          <input
            type="email"
            v-model="student.email"
            placeholder="Enter Email"
            required
          />
        </div>

        <div class="form-group">
          <label>Password</label>
          <input
            type="password"
            v-model="student.password"
            placeholder="Enter Password"
            required
          />
        </div>

        <button type="submit">
          Register
        </button>

        <p class="login-link">
          Already have an account?
          <RouterLink to="/student-login">
            Login
          </RouterLink>
        </p>

      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const student = reactive({
  user_id: "",
  full_name: "",
  roll_no: "",
  branch: "",
  cgpa: "",
  passout_year: "",
  email: "",
  password: ""
});

const register = async () => {
  try {
    const response = await fetch("http://127.0.0.1:5000/api/student/signup", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify(student)
    });

    const data = await response.json();

    if (response.ok) {
      alert(data.message);
      router.push("/student-login");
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
*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial,sans-serif;
}

.signup-container{
min-height:100vh;
display:flex;
justify-content:center;
align-items:center;
background:#f4f6f9;
padding:20px;
}

.signup-card{
width:420px;
background:white;
padding:30px;
border-radius:10px;
box-shadow:0 4px 10px rgba(0,0,0,.15);
}

h2{
text-align:center;
margin-bottom:20px;
}

.form-group{
margin-bottom:15px;
}

label{
display:block;
margin-bottom:5px;
font-weight:bold;
}

input,
select{
width:100%;
padding:10px;
border:1px solid #ccc;
border-radius:5px;
}

button{
width:100%;
padding:12px;
background:#0d6efd;
color:white;
border:none;
border-radius:5px;
cursor:pointer;
font-size:16px;
}

button:hover{
background:#0b5ed7;
}

.login-link{
margin-top:15px;
text-align:center;
}

.login-link a{
text-decoration:none;
color:#0d6efd;
}
</style>