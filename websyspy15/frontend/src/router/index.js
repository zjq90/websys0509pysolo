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
    component: () => import('@/layout/MainLayout.vue'),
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
        path: 'achievements',
        name: 'Achievements',
        component: () => import('@/views/achievements/List.vue'),
        meta: { title: '成果管理' }
      },
      {
        path: 'achievements/create',
        name: 'AchievementCreate',
        component: () => import('@/views/achievements/Form.vue'),
        meta: { title: '添加成果' }
      },
      {
        path: 'achievements/edit/:id',
        name: 'AchievementEdit',
        component: () => import('@/views/achievements/Form.vue'),
        meta: { title: '编辑成果' }
      },
      {
        path: 'achievements/detail/:id',
        name: 'AchievementDetail',
        component: () => import('@/views/achievements/Detail.vue'),
        meta: { title: '成果详情' }
      },
      {
        path: 'approvals',
        name: 'Approvals',
        component: () => import('@/views/approvals/List.vue'),
        meta: { title: '审批管理', roles: ['admin'] }
      },
      {
        path: 'applications',
        name: 'Applications',
        component: () => import('@/views/applications/List.vue'),
        meta: { title: '申请管理' }
      },
      {
        path: 'applications/create',
        name: 'ApplicationCreate',
        component: () => import('@/views/applications/Form.vue'),
        meta: { title: '提交申请', roles: ['postdoc'] }
      },
      {
        path: 'applications/detail/:id',
        name: 'ApplicationDetail',
        component: () => import('@/views/applications/Detail.vue'),
        meta: { title: '申请详情' }
      },
      {
        path: 'workflows',
        name: 'Workflows',
        component: () => import('@/views/workflows/List.vue'),
        meta: { title: '流程配置', roles: ['admin'] }
      },
      {
        path: 'workflows/create',
        name: 'WorkflowCreate',
        component: () => import('@/views/workflows/Form.vue'),
        meta: { title: '创建流程', roles: ['admin'] }
      },
      {
        path: 'workflows/edit/:id',
        name: 'WorkflowEdit',
        component: () => import('@/views/workflows/Form.vue'),
        meta: { title: '编辑流程', roles: ['admin'] }
      },
      {
        path: 'statistics',
        name: 'Statistics',
        component: () => import('@/views/statistics/Index.vue'),
        meta: { title: '统计分析' }
      },
      {
        path: 'profile',
        name: 'Profile',
        component: () => import('@/views/Profile.vue'),
        meta: { title: '个人中心' }
      }
    ]
  },
  {
    path: '/:pathMatch(.*)*',
    name: 'NotFound',
    component: () => import('@/views/NotFound.vue')
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  
  if (to.meta.requiresAuth && !userStore.isLoggedIn) {
    next({ path: '/login', query: { redirect: to.fullPath } })
    return
  }
  
  if (to.meta.roles && to.meta.roles.length > 0) {
    if (!to.meta.roles.includes(userStore.userInfo?.role)) {
      next('/dashboard')
      return
    }
  }
  
  next()
})

export default router
