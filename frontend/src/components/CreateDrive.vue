<template>
  <div class="container py-5">
    <div class="row justify-content-center">
      <div class="col-lg-8">
        <div class="card shadow">
          <div class="card-header bg-primary text-white">
            <h3 class="mb-0">Create Placement Drive</h3>
          </div>

          <div class="card-body">
            <form @submit.prevent="createDrive">
              <!-- Drive Name -->
              <div class="mb-3">
                <label class="form-label">Drive Name</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="drive.drive_name"
                  required
                />
              </div>

              <!-- Job Title -->
              <div class="mb-3">
                <label class="form-label">Job Title</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="drive.job_title"
                  required
                />
              </div>

              <!-- Description -->
              <div class="mb-3">
                <label class="form-label">Job Description</label>
                <textarea
                  rows="4"
                  class="form-control"
                  v-model="drive.desc"
                  required
                ></textarea>
              </div>

              <!-- Eligible Branches -->
              <div class="mb-3">
                <label class="form-label">Eligible Branches</label>
                <input
                  type="text"
                  class="form-control"
                  placeholder="CSE, IT, ECE"
                  v-model="drive.eligible_branches"
                  required
                />
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Minimum CGPA</label>
                  <input
                    type="number"
                    step="0.1"
                    class="form-control"
                    v-model="drive.min_cgpa"
                    required
                  />
                </div>

                <div class="col-md-6 mb-3">
                  <label class="form-label">Salary (LPA)</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model.number="drive.salary"
                    required
                  />
                </div>
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Vacancies</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="drive.vacancies"
                    required
                  />
                </div>

                <div class="col-md-6 mb-3">
                  <label class="form-label">Job Type</label>

                  <select class="form-select" v-model="drive.job_type">
                    <option value="Full Time">Full Time</option>
                    <option value="Internship">Internship</option>
                    <option value="Hybrid">Hybrid</option>
                    <option value="Remote">Remote</option>
                  </select>
                </div>
              </div>

              <!-- Location -->
              <div class="mb-3">
                <label class="form-label">Location</label>
                <input
                  type="text"
                  class="form-control"
                  v-model="drive.location"
                  required
                />
              </div>

              <div class="row">
                <div class="col-md-6 mb-3">
                  <label class="form-label">Start Passout Year</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="drive.start_year"
                    required
                  />
                </div>

                <div class="col-md-6 mb-3">
                  <label class="form-label">End Passout Year</label>
                  <input
                    type="number"
                    class="form-control"
                    v-model="drive.end_year"
                    required
                  />
                </div>
              </div>

              <!-- Deadline -->
              <div class="mb-4">
                <label class="form-label">Application Deadline</label>
                <input
                  type="datetime-local"
                  class="form-control"
                  v-model="drive.deadline"
                  required
                />
              </div>

              <div class="text-end">
                <button type="submit" class="btn btn-success px-4">
                  Save Drive
                </button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive } from "vue";
import { useRouter } from "vue-router";

const router = useRouter();

const drive = reactive({
  drive_name: "",
  job_title: "",
  desc: "",
  eligible_branches: "",
  min_cgpa: "",
  salary: "",
  vacancies: "",
  job_type: "Full Time",
  location: "",
  start_year: "",
  end_year: "",
  deadline: "",
});

async function createDrive() {
  const token = localStorage.getItem("token");

  try {
    const response = await fetch("http://127.0.0.1:5000/api/company/drives", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify(drive),
    });

    const data = await response.json();

    if (response.ok) {
      alert("Drive Created Successfully");

      router.push("/company-dashboard");

      // OR
      // router.push({ name: "CompanyDashboard" });
    } else {
      alert(data.message);
    }
  } catch (error) {
    console.error(error);
    alert("Something went wrong.");
  }
}
</script>
