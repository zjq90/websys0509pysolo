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
    redirect: '/topic-proposal',
    children: [
      { path: 'topic-proposal', name: 'TopicProposal', component: () => import('../views/TopicProposal.vue'), meta: { title: '开题管理' } },
      { path: 'academic-seminar', name: 'AcademicSeminar', component: () => import('../views/AcademicSeminar.vue'), meta: { title: '学术报告会' } },
      { path: 'mid-term-report', name: 'MidTermReport', component: () => import('../views/MidTermReport.vue'), meta: { title: '中期汇报' } },
      { path: 'academic-exchange', name: 'AcademicExchange', component: () => import('../views/AcademicExchange.vue'), meta: { title: '学术交流项目' } },
      { path: 'departure-assessment', name: 'DepartureAssessment', component: () => import('../views/DepartureAssessment.vue'), meta: { title: '出站考核' } },
      { path: 'departure-material', name: 'DepartureMaterial', component: () => import('../views/DepartureMaterial.vue'), meta: { title: '出站资料' } },
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const user = localStorage.getItem('user')
  if (to.path !== '/login' && !user) {
    next('/login')
  } else {
    next()
  }
})

export default router
