<template>
  <div class="portal-container">
    <div class="portal-header">
      <div style="display: flex; align-items: center; gap: 16px;">
        <span class="portal-logo">博士后招录门户</span>
      </div>
      <div class="portal-header-right">
        <el-button v-if="!isLoggedIn" type="primary" @click="goToLogin">
          登录
        </el-button>
        <el-dropdown v-else @command="handleCommand">
          <div style="cursor: pointer; display: flex; align-items: center; gap: 8px;">
            <el-avatar :size="32" style="background: #409eff;">
              {{ userStore.userName?.charAt(0) }}
            </el-avatar>
            <span>{{ userStore.userName }}</span>
            <el-icon><CaretBottom /></el-icon>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="student">进入学生端</el-dropdown-item>
              <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </div>

    <div class="portal-banner">
      <div style="text-align: center;">
        <h1 style="color: #fff; font-size: 36px; margin-bottom: 16px;">博士后招录信息</h1>
        <p style="color: rgba(255,255,255,0.9); font-size: 18px;">
          欢迎访问博士后招录门户，查看最新招录信息，选择适合您的研究方向
        </p>
      </div>
    </div>

    <div class="portal-content">
      <div class="filter-section">
        <div class="filter-row">
          <span class="filter-label">招录年份：</span>
          <el-radio-group v-model="filters.year" @change="loadPlans">
            <el-radio-button value="">全部</el-radio-button>
            <el-radio-button v-for="y in years" :key="y" :label="y">{{ y }}</el-radio-button>
          </el-radio-group>
        </div>
        <div class="filter-row">
          <span class="filter-label">招录类型：</span>
          <el-radio-group v-model="filters.type" @change="loadPlans">
            <el-radio-button value="">全部</el-radio-button>
            <el-radio-button label="mobile">流动站</el-radio-button>
            <el-radio-button label="workstation">工作站</el-radio-button>
          </el-radio-group>
        </div>
        <div class="filter-row">
          <span class="filter-label">学科：</span>
          <el-select v-model="filters.subject" placeholder="全部学科" clearable style="width: 200px;" @change="loadPlans">
            <el-option v-for="s in subjects" :key="s" :label="s" :value="s" />
          </el-select>
        </div>
      </div>

      <div class="plans-grid">
        <div v-for="plan in plans" :key="plan.id" class="plan-card" @click="viewPlanDetail(plan)">
          <div class="plan-card-header">
            <el-tag :type="plan.type === 'mobile' ? 'primary' : 'success'" size="large">
              {{ plan.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
            <span class="plan-year">{{ plan.year }}年</span>
          </div>
          <h3 class="plan-title">{{ plan.plan_name }}</h3>
          <div class="plan-info">
            <div class="info-item">
              <el-icon><User /></el-icon>
              <span>计划名额：{{ plan.quota }}人</span>
            </div>
            <div class="info-item">
              <el-icon><Calendar /></el-icon>
              <span>{{ formatDate(plan.start_date) }} 至 {{ formatDate(plan.end_date) }}</span>
            </div>
          </div>
          <div class="plan-advisors">
            <span class="advisors-label">招录导师：</span>
            <div class="advisors-list">
              <el-tag v-for="(name, index) in plan.advisor_names.slice(0, 3)" :key="index" size="small" type="info">
                {{ name }}
              </el-tag>
              <el-tag v-if="plan.advisor_names.length > 3" size="small" type="info">
                +{{ plan.advisor_names.length - 3 }}
              </el-tag>
            </div>
          </div>
          <p class="plan-description">
            {{ plan.description }}
          </p>
        </div>

        <div v-if="plans.length === 0 && !loading" style="grid-column: 1 / -1; text-align: center; padding: 60px; color: #909399;">
          暂无招录计划
        </div>
      </div>
    </div>

    <el-dialog v-model="detailVisible" title="招录计划详情" width="800px" top="5vh">
      <div v-if="currentPlan">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
          <div>
            <el-tag :type="currentPlan.type === 'mobile' ? 'primary' : 'success'" size="large" style="margin-right: 12px;">
              {{ currentPlan.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
            <span style="font-size: 20px; font-weight: 600;">{{ currentPlan.plan_name }}</span>
          </div>
          <span style="color: #909399;">{{ currentPlan.year }}年</span>
        </div>

        <el-descriptions :column="2" border>
          <el-descriptions-item label="计划名额">{{ currentPlan.quota }}人</el-descriptions-item>
          <el-descriptions-item label="报名时间">
            {{ formatDate(currentPlan.start_date) }} 至 {{ formatDate(currentPlan.end_date) }}
          </el-descriptions-item>
          <el-descriptions-item label="发布时间">{{ formatTime(currentPlan.published_at) }}</el-descriptions-item>
          <el-descriptions-item label="创建时间">{{ formatTime(currentPlan.created_at) }}</el-descriptions-item>
          <el-descriptions-item label="计划描述" :span="2">{{ currentPlan.description }}</el-descriptions-item>
        </el-descriptions>

        <h4 style="margin: 20px 0 12px;">招录导师信息</h4>
        <el-table :data="currentPlan.advisors" size="small">
          <el-table-column prop="name" label="姓名" width="100" />
          <el-table-column prop="department" label="科室" width="150" />
          <el-table-column prop="title" label="职称" width="120" />
          <el-table-column prop="subject" label="学科" />
          <el-table-column prop="research_direction" label="研究方向" show-overflow-tooltip />
        </el-table>

        <div style="margin-top: 20px; text-align: right;">
          <el-button @click="detailVisible = false">关闭</el-button>
          <el-button v-if="isLoggedIn" type="primary" @click="applyForPlan">
            立即报名
          </el-button>
          <el-button v-else type="primary" @click="goToLogin">
            登录后报名
          </el-button>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { commonAPI } from '@/api'
import { useUserStore } from '@/store'
import { User, Calendar, CaretBottom } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const plans = ref([])
const subjects = ref([])
const detailVisible = ref(false)
const currentPlan = ref(null)

const filters = reactive({
  year: '',
  type: '',
  subject: ''
})

const isLoggedIn = computed(() => !!userStore.token)

const years = computed(() => {
  const currentYear = dayjs().year()
  return Array.from({ length: 3 }, (_, i) => currentYear - i + 1)
})

onMounted(() => {
  loadPlans()
})

async function loadPlans() {
  loading.value = true
  try {
    const params = { is_published: true }
    if (filters.year) params.year = filters.year
    if (filters.type) params.type = filters.type
    
    const data = await commonAPI.getPublicRecruitmentPlans(params)
    
    if (filters.subject) {
      plans.value = data.filter(p => 
        p.advisors?.some(a => a.subject === filters.subject)
      )
    } else {
      plans.value = data
    }

    const subjectSet = new Set()
    data.forEach(p => {
      p.advisors?.forEach(a => {
        if (a.subject) subjectSet.add(a.subject)
      })
    })
    subjects.value = Array.from(subjectSet)

    plans.value = plans.value.map(p => ({
      ...p,
      advisor_names: p.advisors?.map(a => a.name) || []
    }))
  } catch (error) {
    console.error('加载招录计划失败:', error)
  } finally {
    loading.value = false
  }
}

function viewPlanDetail(plan) {
  currentPlan.value = plan
  detailVisible.value = true
}

async function applyForPlan() {
  if (!currentPlan.value) return
  detailVisible.value = false
  router.push({ path: '/portal/apply', query: { plan_id: currentPlan.value.id } })
}

function goToLogin() {
  router.push('/login')
}

function handleCommand(command) {
  if (command === 'logout') {
    userStore.logout()
    ElMessage.success('已退出登录')
  } else if (command === 'student') {
    router.push('/student/dashboard')
  }
}

function formatDate(date) {
  return dayjs(date).format('YYYY-MM-DD')
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}
</script>

<style scoped>
.portal-container {
  min-height: 100vh;
  background: #f5f7fa;
}

.portal-header {
  background: #fff;
  padding: 0 40px;
  height: 64px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.portal-logo {
  font-size: 22px;
  font-weight: 700;
  color: #409eff;
}

.portal-banner {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 60px 20px;
}

.portal-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 30px 20px;
}

.filter-section {
  background: #fff;
  padding: 24px;
  border-radius: 8px;
  margin-bottom: 24px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
}

.filter-row {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 16px;
}

.filter-row:last-child {
  margin-bottom: 0;
}

.filter-label {
  font-weight: 600;
  color: #303133;
  min-width: 80px;
}

.plans-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(380px, 1fr));
  gap: 20px;
}

.plan-card {
  background: #fff;
  border-radius: 8px;
  padding: 24px;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.05);
}

.plan-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
}

.plan-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.plan-year {
  color: #909399;
  font-size: 14px;
}

.plan-title {
  font-size: 18px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 16px 0;
}

.plan-info {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin-bottom: 16px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #606266;
  font-size: 14px;
}

.plan-advisors {
  margin-bottom: 12px;
}

.advisors-label {
  font-size: 14px;
  color: #909399;
  margin-right: 8px;
}

.advisors-list {
  display: inline-flex;
  gap: 6px;
  flex-wrap: wrap;
}

.plan-description {
  color: #606266;
  font-size: 14px;
  line-height: 1.6;
  margin: 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
</style>
