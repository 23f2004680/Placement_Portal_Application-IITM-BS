import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '@/components/HomeView.vue';
import AdminLogin from '@/components/AdminLogin.vue';
import StudentLogin from '@/components/StudentLogin.vue'; 
import CompanyLogin from '@/components/CompanyLogin.vue';
import CompanySignup from '@/components/CompanySignup.vue';
import StudentSignup from '@/components/StudentSignup.vue';
import AdminDashboard from '@/views/AdminDashboard.vue';
import StudentDashboard from '@/components/StudentDashboard.vue'; 
import CompanyDashboard from '@/components/CompanyDashboard.vue'; 
import StudentHistory from '@/components/StudentHistory.vue';
import CompanyDetails from '@/components/CompanyDetails.vue'; 
import CreateDrive from '@/components/CreateDrive.vue';
import DriveDetails from '@/components/DriveDetails.vue';
import DriveApplications from '@/components/DriveApplications.vue'; 
import StudentProfile from "@/components/StudentProfile.vue";
import ReportsManagement from "@/components/ReportsManagement.vue";
import StatisticsManagement from "@/components/StatisticsManagement.vue";

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/admin-login',
      name: 'admin-login',
      component: AdminLogin,
    },
    {
      path: '/student-login',
      name: 'student-login',
      component: StudentLogin,
    },
    { 
      path: '/company-login',
      name: 'company-login',
      component: CompanyLogin,
    },
    {
      path: '/company-signup',
      name: 'company-signup',
      component: CompanySignup,
    },
    {
      path: '/student-signup',
      name: 'student-signup',
      component: StudentSignup,
    },
    {
      path: '/admin-dashboard',
      name: 'admin-dashboard',
      component: AdminDashboard,
    },
    {
      path: '/student-dashboard',
      name: 'student-dashboard',
      component: StudentDashboard,
    },
    {
      path: '/company-dashboard',
      name: 'company-dashboard',
      component: CompanyDashboard,
    },
    {
      path: '/student-history',
      name: 'student-history',
      component: StudentHistory,   
    },
    {
      path: '/student/company/:companyId',
      name: 'CompanyDetails',
      component: CompanyDetails,
    },
    {
      path: '/create-drive',
      name: 'create-drive',
      component: CreateDrive,
    },
    {
      path: "/student/drive/:id",
      name: "DriveDetails",
      component: DriveDetails,
    },
    {
      path: "/company/drive/:driveId/applications",
      name: "DriveApplications",
      component: DriveApplications,
    },
    {
    path:"/student/profile",
    name:"StudentProfile",
    component:StudentProfile
},{
  path: "/admin/reports",
  component: ReportsManagement
},
{
  path: "/admin/statistics",
  component: StatisticsManagement
}
  ],
})

export default router
