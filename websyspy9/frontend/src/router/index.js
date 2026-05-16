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
    meta: { requiresAuth: true },
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页' }
      },
      {
        path: 'users',
        name: 'Users',
        component: () => import('@/views/system/Users.vue'),
        meta: { title: '用户管理' }
      },
      {
        path: 'roles',
        name: 'Roles',
        component: () => import('@/views/system/Roles.vue'),
        meta: { title: '角色管理' }
      },
      {
        path: 'permissions',
        name: 'Permissions',
        component: () => import('@/views/system/Permissions.vue'),
        meta: { title: '权限管理' }
      },
      {
        path: 'departments',
        name: 'Departments',
        component: () => import('@/views/system/Departments.vue'),
        meta: { title: '部门管理' }
      },
      {
        path: 'menus',
        name: 'Menus',
        component: () => import('@/views/system/Menus.vue'),
        meta: { title: '菜单管理' }
      },
      {
        path: 'semesters',
        name: 'Semesters',
        component: () => import('@/views/base/Semesters.vue'),
        meta: { title: '学期管理' }
      },
      {
        path: 'teachers',
        name: 'Teachers',
        component: () => import('@/views/base/Teachers.vue'),
        meta: { title: '教师管理' }
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/base/Students.vue'),
        meta: { title: '学生管理' }
      },
      {
        path: 'classrooms',
        name: 'Classrooms',
        component: () => import('@/views/base/Classrooms.vue'),
        meta: { title: '教室管理' }
      },
      {
        path: 'courses',
        name: 'Courses',
        component: () => import('@/views/base/Courses.vue'),
        meta: { title: '课程管理' }
      },
      {
        path: 'templates',
        name: 'Templates',
        component: () => import('@/views/base/Templates.vue'),
        meta: { title: '系统模板' }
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
    next('/')
  } else {
    next()
  }
})

export default router
