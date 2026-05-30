import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/store'

const routes = [
  {
    path: '/',
    redirect: '/portal'
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录', requiresAuth: false }
  },
  {
    path: '/portal',
    name: 'Portal',
    component: () => import('@/views/portal/Index.vue'),
    meta: { title: '博士后招录门户', requiresAuth: false }
  },
  {
    path: '/portal/plan/:id',
    name: 'PortalPlanDetail',
    component: () => import('@/views/portal/PlanDetail.vue'),
    meta: { title: '招录计划详情', requiresAuth: false }
  },
  {
    path: '/403',
    name: 'Forbidden',
    component: () => import('@/views/Forbidden.vue'),
    meta: { title: '无权限', requiresAuth: false }
  },
  {
    path: '/admin',
    component: () => import('@/views/layout/AdminLayout.vue'),
    meta: { requiresAuth: true, roles: ['admin'] },
    children: [
      { path: '', redirect: '/admin/dashboard' },
      { path: 'dashboard', name: 'AdminDashboard', component: () => import('@/views/admin/Dashboard.vue'), meta: { title: '控制台' } },
      { path: 'users', name: 'AdminUsers', component: () => import('@/views/admin/Users.vue'), meta: { title: '用户管理' } },
      { path: 'recruitment-settings', name: 'AdminRecruitmentSettings', component: () => import('@/views/admin/RecruitmentSettings.vue'), meta: { title: '招录设置' } },
      { path: 'advisor-qualifications', name: 'AdminAdvisorQualifications', component: () => import('@/views/admin/AdvisorQualifications.vue'), meta: { title: '导师资格审批' } },
      { path: 'recruitment-applications', name: 'AdminRecruitmentApplications', component: () => import('@/views/admin/RecruitmentApplications.vue'), meta: { title: '招录申请审批' } },
      { path: 'recruitment-plans', name: 'AdminRecruitmentPlans', component: () => import('@/views/admin/RecruitmentPlans.vue'), meta: { title: '招录计划管理' } },
      { path: 'advisor-library', name: 'AdminAdvisorLibrary', component: () => import('@/views/admin/AdvisorLibrary.vue'), meta: { title: '导师库管理' } },
      { path: 'approval-processes', name: 'AdminApprovalProcesses', component: () => import('@/views/admin/ApprovalProcesses.vue'), meta: { title: '审批流程管理' } },
      { path: 'applications', name: 'AdminApplications', component: () => import('@/views/admin/Applications.vue'), meta: { title: '报名申请管理' } },
      { path: 'departments', name: 'AdminDepartments', component: () => import('@/views/admin/Departments.vue'), meta: { title: '基础数据管理' } }
    ]
  },
  {
    path: '/advisor',
    component: () => import('@/views/layout/AdvisorLayout.vue'),
    meta: { requiresAuth: true, roles: ['advisor'] },
    children: [
      { path: '', redirect: '/advisor/dashboard' },
      { path: 'dashboard', name: 'AdvisorDashboard', component: () => import('@/views/advisor/Dashboard.vue'), meta: { title: '控制台' } },
      { path: 'profile', name: 'AdvisorProfile', component: () => import('@/views/advisor/Profile.vue'), meta: { title: '个人资料' } },
      { path: 'qualifications', name: 'AdvisorQualifications', component: () => import('@/views/advisor/Qualifications.vue'), meta: { title: '导师资格申请' } },
      { path: 'recruitments', name: 'AdvisorRecruitments', component: () => import('@/views/advisor/Recruitments.vue'), meta: { title: '招录申请' } },
      { path: 'applicants', name: 'AdvisorApplicants', component: () => import('@/views/advisor/Applicants.vue'), meta: { title: '我的申请人' } }
    ]
  },
  {
    path: '/student',
    component: () => import('@/views/layout/StudentLayout.vue'),
    meta: { requiresAuth: true, roles: ['student'] },
    children: [
      { path: '', redirect: '/student/dashboard' },
      { path: 'dashboard', name: 'StudentDashboard', component: () => import('@/views/student/Dashboard.vue'), meta: { title: '控制台' } },
      { path: 'profile', name: 'StudentProfile', component: () => import('@/views/student/Profile.vue'), meta: { title: '个人资料' } },
      { path: 'applications', name: 'StudentApplications', component: () => import('@/views/student/Applications.vue'), meta: { title: '我的申请' } },
      { path: 'applications/new', name: 'StudentApplicationNew', component: () => import('@/views/student/ApplicationNew.vue'), meta: { title: '提交报名申请' } },
      { path: 'applications/:id', name: 'StudentApplicationDetail', component: () => import('@/views/student/ApplicationDetail.vue'), meta: { title: '申请详情' } }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue'),
    meta: { title: '页面不存在' }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach(async (to, from, next) => {
  const userStore = useUserStore()
  const title = to.meta?.title ? `${to.meta.title} - 博士后招录管理系统` : '博士后招录管理系统'
  document.title = title

  if (to.path === '/login') {
    if (userStore.isLoggedIn) {
      next(userStore.getDashboardPath(userStore.userRole))
      return
    }
    next()
    return
  }

  if (to.meta?.requiresAuth) {
    if (!userStore.isLoggedIn) {
      next({ path: '/login', query: { redirect: to.fullPath } })
      return
    }

    const requiredRoles = to.meta?.roles || []
    if (requiredRoles.length > 0 && !requiredRoles.includes(userStore.userRole)) {
      next('/403')
      return
    }

    if (!userStore.user) {
      try {
        await userStore.fetchCurrentUser()
      } catch (error) {
        next({ path: '/login', query: { redirect: to.fullPath } })
        return
      }
    }
  }

  next()
})

export default router
