import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { title: '登录' }
  },
  {
    path: '/',
    component: () => import('@/views/Layout.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '首页', requiresAuth: true }
      },
      {
        path: 'students',
        name: 'Students',
        component: () => import('@/views/Students.vue'),
        meta: { title: '学生管理', requiresAuth: true, roles: ['admin', 'department_admin', 'teacher'] }
      },
      {
        path: 'departments',
        name: 'Departments',
        component: () => import('@/views/Departments.vue'),
        meta: { title: '院系管理', requiresAuth: true, roles: ['admin'] }
      },
      {
        path: 'courses',
        name: 'Courses',
        component: () => import('@/views/Courses.vue'),
        meta: { title: '课程管理', requiresAuth: true, roles: ['admin', 'department_admin'] }
      },
      {
        path: 'training-programs',
        name: 'TrainingPrograms',
        component: () => import('@/views/TrainingPrograms.vue'),
        meta: { title: '培养方案', requiresAuth: true }
      },
      {
        path: 'personal-plan',
        name: 'PersonalPlan',
        component: () => import('@/views/PersonalPlan.vue'),
        meta: { title: '个人培养计划', requiresAuth: true, roles: ['admin', 'student'] }
      },
      {
        path: 'grades',
        name: 'Grades',
        component: () => import('@/views/Grades.vue'),
        meta: { title: '成绩管理', requiresAuth: true }
      },
      {
        path: 'thesis',
        name: 'Thesis',
        component: () => import('@/views/Thesis.vue'),
        meta: { title: '论文管理', requiresAuth: true }
      },
      {
        path: 'joint-training',
        name: 'JointTraining',
        component: () => import('@/views/JointTraining.vue'),
        meta: { title: '联合培养', requiresAuth: true }
      },
      {
        path: 'evaluations',
        name: 'Evaluations',
        component: () => import('@/views/Evaluations.vue'),
        meta: { title: '导师评价', requiresAuth: true }
      },
      {
        path: 'my-grades',
        name: 'MyGrades',
        component: () => import('@/views/MyGrades.vue'),
        meta: { title: '我的成绩', requiresAuth: true, roles: ['student'] }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  document.title = to.meta.title || '研究生培养管理系统'
  
  const token = localStorage.getItem('token')
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  
  if (to.meta.requiresAuth && !token) {
    next('/login')
  } else if (to.meta.roles && !to.meta.roles.includes(user.role)) {
    next('/dashboard')
  } else if (to.path === '/login' && token) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
