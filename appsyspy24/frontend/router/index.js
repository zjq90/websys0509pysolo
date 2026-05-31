import { createRouter, createWebHashHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    redirect: '/calculator'
  },
  {
    path: '/calculator',
    name: 'calculator',
    component: () => import('../pages/calculator/index.vue'),
    meta: { title: '贷款计算器' }
  },
  {
    path: '/compare',
    name: 'compare',
    component: () => import('../pages/compare/index.vue'),
    meta: { title: '方案对比' }
  },
  {
    path: '/repayment',
    name: 'repayment',
    component: () => import('../pages/repayment/index.vue'),
    meta: { title: '还款管理' }
  },
  {
    path: '/tax',
    name: 'tax',
    component: () => import('../pages/tax/index.vue'),
    meta: { title: '税费估算' }
  },
  {
    path: '/lpr',
    name: 'lpr',
    component: () => import('../pages/lpr/index.vue'),
    meta: { title: 'LPR利率' }
  }
]

const router = createRouter({
  history: createWebHashHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  document.title = to.meta.title || '房贷计算器'
  next()
})

export default router
