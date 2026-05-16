import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    redirect: '/dashboard'
  },
  {
    path: '/',
    component: () => import('@/layouts/MainLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页' }
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/admin/Students.vue'),
        meta: { title: '学生管理', role: 'admin' }
      },
      {
        path: 'warning-items',
        name: 'WarningItems',
        component: () => import('@/views/admin/WarningItems.vue'),
        meta: { title: '预警设置', role: 'admin' }
      },
      {
        path: 'warning-content-settings',
        name: 'WarningContentSettings',
        component: () => import('@/views/admin/WarningContentSettings.vue'),
        meta: { title: '预警内容设置', role: 'admin' }
      },
      {
        path: 'warning-records',
        name: 'WarningRecords',
        component: () => import('@/views/admin/WarningRecords.vue'),
        meta: { title: '预警反馈管理', role: 'admin' }
      },
      {
        path: 'progress-processes',
        name: 'ProgressProcesses',
        component: () => import('@/views/admin/ProgressProcesses.vue'),
        meta: { title: '进度流程管理', role: 'admin' }
      },
      {
        path: 'student/warnings',
        name: 'StudentWarnings',
        component: () => import('@/views/student/Warnings.vue'),
        meta: { title: '我的预警' }
      },
      {
        path: 'student/progress',
        name: 'StudentProgress',
        component: () => import('@/views/student/Progress.vue'),
        meta: { title: '我的进度' }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  const token = userStore.token

  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.path === '/login' && token) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
