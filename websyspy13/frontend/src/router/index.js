import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue')
  },
  {
    path: '/',
    component: () => import('../views/Layout.vue'),
    redirect: '/dashboard',
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('../views/Dashboard.vue'), meta: { title: '系统首页' } },
      { path: 'profile', name: 'Profile', component: () => import('../views/Profile.vue'), meta: { title: '个人资料' } },
      { path: 'application', name: 'Application', component: () => import('../views/Application.vue'), meta: { title: '进出站申请' } },
      { path: 'approval', name: 'Approval', component: () => import('../views/Approval.vue'), meta: { title: '审批管理' } },
      { path: 'checkin', name: 'Checkin', component: () => import('../views/Checkin.vue'), meta: { title: '报到管理' } },
      { path: 'assessment', name: 'Assessment', component: () => import('../views/Assessment.vue'), meta: { title: '考核管理' } },
      { path: 'statistics', name: 'Statistics', component: () => import('../views/Statistics.vue'), meta: { title: '统计分析' } },
      { path: 'exit-check', name: 'ExitCheck', component: () => import('../views/ExitCheck.vue'), meta: { title: '出站条件' } },
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  if (to.path !== '/login' && !localStorage.getItem('user')) {
    next('/login')
  } else {
    next()
  }
})

export default router
