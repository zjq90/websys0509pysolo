import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/store/user'
import Login from '@/views/Login.vue'
import AdminLayout from '@/layouts/AdminLayout.vue'
import StudentLayout from '@/layouts/StudentLayout.vue'
import AdminDashboard from '@/views/admin/Dashboard.vue'
import StudentDashboard from '@/views/student/Dashboard.vue'
import StudentNotices from '@/views/student/Notices.vue'
import StudentTutors from '@/views/student/Tutors.vue'
import NotFound from '@/views/NotFound.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
    meta: { title: '登录' }
  },
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/admin',
    component: AdminLayout,
    meta: { requiresAuth: true, role: 'admin' },
    children: [
      {
        path: 'dashboard',
        name: 'AdminDashboard',
        component: AdminDashboard,
        meta: { title: '管理首页' }
      }
    ]
  },
  {
    path: '/student',
    component: StudentLayout,
    meta: { requiresAuth: true, role: 'student' },
    children: [
      {
        path: 'dashboard',
        name: 'StudentDashboard',
        component: StudentDashboard,
        meta: { title: '学生首页' }
      },
      {
        path: 'tutors',
        name: 'StudentTutors',
        component: StudentTutors,
        meta: { title: '导师风采' }
      },
      {
        path: 'notices',
        name: 'StudentNotices',
        component: StudentNotices,
        meta: { title: '通知公告' }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: NotFound
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  document.title = to.meta.title ? `${to.meta.title} - 研究生管理系统` : '研究生管理系统'
  
  if (to.meta.requiresAuth) {
    if (!userStore.token) {
      next('/login')
    } else if (to.meta.role && userStore.user.role !== to.meta.role && userStore.user.role !== 'admin') {
      next('/login')
    } else {
      next()
    }
  } else {
    next()
  }
})

export default router
