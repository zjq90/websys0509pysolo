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
    name: 'Layout',
    component: () => import('@/views/Layout.vue'),
    redirect: '/dashboard',
    meta: { requiresAuth: true },
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页' }
      },
      {
        path: 'departments',
        name: 'Departments',
        component: () => import('@/views/DepartmentList.vue'),
        meta: { title: '院系管理', roles: ['admin'] }
      },
      {
        path: 'supervisors',
        name: 'Supervisors',
        component: () => import('@/views/SupervisorList.vue'),
        meta: { title: '导师管理', roles: ['admin', 'supervisor'] }
      },
      {
        path: 'supervisors/showcase',
        name: 'SupervisorShowcase',
        component: () => import('@/views/SupervisorShowcase.vue'),
        meta: { title: '导师风采' }
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/StudentList.vue'),
        meta: { title: '学生管理', roles: ['admin', 'supervisor'] }
      },
      {
        path: 'selection/schedules',
        name: 'SelectionSchedules',
        component: () => import('@/views/SelectionScheduleList.vue'),
        meta: { title: '互选计划', roles: ['admin'] }
      },
      {
        path: 'selection/apply',
        name: 'SelectionApply',
        component: () => import('@/views/SelectionApply.vue'),
        meta: { title: '导师申请', roles: ['student'] }
      },
      {
        path: 'selection/applications',
        name: 'SelectionApplications',
        component: () => import('@/views/SelectionApplicationList.vue'),
        meta: { title: '申请审核', roles: ['admin', 'supervisor'] }
      },
      {
        path: 'selection/supervisions',
        name: 'Supervisions',
        component: () => import('@/views/SupervisionList.vue'),
        meta: { title: '指导关系' }
      },
      {
        path: 'defenses',
        name: 'Defenses',
        component: () => import('@/views/DefenseList.vue'),
        meta: { title: '答辩管理' }
      },
      {
        path: 'defenses/apply',
        name: 'DefenseApply',
        component: () => import('@/views/DefenseApply.vue'),
        meta: { title: '答辩申请', roles: ['student'] }
      },
      {
        path: 'users',
        name: 'Users',
        component: () => import('@/views/UserList.vue'),
        meta: { title: '用户管理', roles: ['admin'] }
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue'),
        meta: { title: '个人中心' }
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
  
  if (to.meta.requiresAuth !== false && !userStore.token) {
    next('/login')
  } else if (to.meta.roles && !to.meta.roles.includes(userStore.user?.role)) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
