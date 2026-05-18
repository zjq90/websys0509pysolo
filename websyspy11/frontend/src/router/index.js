import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/Login.vue'),
    meta: { requiresAuth: false }
  },
  {
    path: '/',
    component: () => import('@/views/Layout.vue'),
    meta: { requiresAuth: true },
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/Dashboard.vue'),
        meta: { title: '仪表盘' }
      },
      {
        path: 'meetings',
        name: 'Meetings',
        component: () => import('@/views/meetings/List.vue'),
        meta: { title: '会议管理' }
      },
      {
        path: 'meetings/create',
        name: 'MeetingCreate',
        component: () => import('@/views/meetings/Form.vue'),
        meta: { title: '创建会议' }
      },
      {
        path: 'meetings/:id',
        name: 'MeetingDetail',
        component: () => import('@/views/meetings/Detail.vue'),
        meta: { title: '会议详情' }
      },
      {
        path: 'attendance',
        name: 'Attendance',
        component: () => import('@/views/attendance/MyAttendance.vue'),
        meta: { title: '我的考勤' }
      },
      {
        path: 'attendance/checkin/:meetingId',
        name: 'Checkin',
        component: () => import('@/views/attendance/Checkin.vue'),
        meta: { title: '打卡' }
      },
      {
        path: 'leave',
        name: 'LeaveList',
        component: () => import('@/views/leave/List.vue'),
        meta: { title: '我的请假' }
      },
      {
        path: 'leave/apply',
        name: 'LeaveApply',
        component: () => import('@/views/leave/Apply.vue'),
        meta: { title: '申请请假' }
      },
      {
        path: 'admin/users',
        name: 'AdminUsers',
        component: () => import('@/views/admin/Users.vue'),
        meta: { title: '用户管理', requiresAdmin: true }
      },
      {
        path: 'admin/attendance',
        name: 'AdminAttendance',
        component: () => import('@/views/admin/Attendance.vue'),
        meta: { title: '考勤管理', requiresAdmin: true }
      },
      {
        path: 'admin/leave-approval',
        name: 'LeaveApproval',
        component: () => import('@/views/admin/LeaveApproval.vue'),
        meta: { title: '请假审批', requiresAdmin: true }
      },
      {
        path: 'statistics',
        name: 'Statistics',
        component: () => import('@/views/statistics/Index.vue'),
        meta: { title: '统计报表', requiresAdmin: true }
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
  history: createWebHistory(process.env.BASE_URL),
  routes
})

router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()
  
  if (to.meta.requiresAuth && !authStore.isLoggedIn) {
    next('/login')
  } else if (to.meta.requiresAdmin && authStore.user?.user_type !== '管理员') {
    next('/dashboard')
  } else if (to.path === '/login' && authStore.isLoggedIn) {
    next('/dashboard')
  } else {
    next()
  }
})

export default router
