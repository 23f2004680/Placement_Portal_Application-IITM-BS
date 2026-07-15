<template>
  <div class="container mt-4">
    <div class="card shadow">
      <div class="card-header bg-primary text-white">
        <h4>Edit Profile</h4>
      </div>

      <div class="card-body">
        <div class="mb-3">
          <label>Phone</label>

          <input class="form-control" v-model="phone" />
        </div>

        <div class="mb-3">
          <label>LinkedIn</label>

          <input class="form-control" v-model="linkedin" />
        </div>

        <div class="mb-3">
          <label>GitHub</label>

          <input class="form-control" v-model="github" />
        </div>

        <div class="mb-3">
          <label>Resume (PDF)</label>

          <input class="form-control" type="file" @change="selectResume" />
        </div>

        <button class="btn btn-success me-2" @click="updateProfile">
          Save Profile
        </button>

        <button class="btn btn-primary" @click="uploadResume">
          Upload Resume
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>

import { useRouter } from "vue-router";

const router = useRouter();
import { ref } from "vue";

const phone = ref("");
const linkedin = ref("");
const github = ref("");

const resume = ref(null);

const token = localStorage.getItem("token");

const selectResume = (event) => {
  resume.value = event.target.files[0];
};

const updateProfile = async () => {
  try {
    const response = await fetch(
      "http://127.0.0.1:5000/api/student/profile",
      {
        method: "PUT",
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          phone: phone.value,
          linkedin: linkedin.value,
          github: github.value,
        }),
      }
    );

    const data = await response.json();

    if (!response.ok) {
      alert(data.message || "Failed to update profile");
      return;
    }

    alert("Profile updated successfully!");

    // Redirect to Student Dashboard
    router.push("/student-dashboard");

  } catch (err) {
    console.error(err);
    alert("Server error");
  }
};

const uploadResume = async () => {
  if (!resume.value) {
    alert("Please choose a PDF.");

    return;
  }

  const formData = new FormData();

  formData.append("resume", resume.value);

  const response = await fetch(
    "http://127.0.0.1:5000/api/student/resume",

    {
      method: "POST",

      headers: {
        Authorization: `Bearer ${token}`,
      },

      body: formData,
    },
  );

  const data = await response.json();

  alert(data.message);
};
</script>
