import { createRouter, createWebHistory } from 'vue-router'
import store from '@/store'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页', requiresAuth: true }
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/student/Profile.vue'),
        meta: { title: '个人信息', requiresAuth: true, roles: ['student', 'admin', 'college_admin'] }
      },
      {
        path: 'thesis',
        name: 'Thesis',
        component: () => import('@/views/student/Thesis.vue'),
        meta: { title: '论文管理', requiresAuth: true, roles: ['student', 'admin', 'college_admin'] }
      },
      {
        path: 'plagiarism',
        name: 'Plagiarism',
        component: () => import('@/views/student/Plagiarism.vue'),
        meta: { title: '查重管理', requiresAuth: true, roles: ['student', 'admin', 'college_admin'] }
      },
      {
        path: 'achievements',
        name: 'Achievements',
        component: () => import('@/views/student/Achievements.vue'),
        meta: { title: '科研成果', requiresAuth: true, roles: ['student', 'admin', 'college_admin'] }
      },
      {
        path: 'degree-application',
        name: 'DegreeApplication',
        component: () => import('@/views/student/DegreeApplication.vue'),
        meta: { title: '学位申请', requiresAuth: true, roles: ['student', 'admin', 'college_admin'] }
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/admin/Students.vue'),
        meta: { title: '学生管理', requiresAuth: true, roles: ['admin', 'college_admin'] }
      },
      {
        path: 'thesis-review',
        name: 'ThesisReview',
        component: () => import('@/views/admin/ThesisReview.vue'),
        meta: { title: '论文审核', requiresAuth: true, roles: ['admin', 'college_admin'] }
      },
      {
        path: 'degree-review',
        name: 'DegreeReview',
        component: () => import('@/views/admin/DegreeReview.vue'),
        meta: { title: '学位审核', requiresAuth: true, roles: ['admin', 'college_admin'] }
      },
      {
        path: 'colleges',
        name: 'Colleges',
        component: () => import('@/views/admin/Colleges.vue'),
        meta: { title: '学院专业', requiresAuth: true, roles: ['admin'] }
      },
      {
        path: 'certificates',
        name: 'Certificates',
        component: () => import('@/views/admin/Certificates.vue'),
        meta: { title: '证书管理', requiresAuth: true, roles: ['admin'] }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(process.env.BASE_URL),
  routes
})

router.beforeEach((to, from, next) => {
  document.title = `${to.meta.title || '研究生学位管理系统'}`
  
  const token = store.state.token
  const userRole = store.state.user?.role
  
  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.path === '/login' && token) {
    next('/')
  } else if (to.meta.roles && userRole && !to.meta.roles.includes(userRole)) {
    next('/403')
  } else {
    next()
  }
})

export default router
