<template>
  <div class="portal-container">
    <div class="portal-header">
      <div class="header-content">
        <h1>博士后招录管理系统</h1>
        <p>欢迎申请博士后岗位</p>
      </div>
    </div>
    
    <div class="portal-main">
      <div class="filter-section">
        <el-row :gutter="20">
          <el-col :span="6">
            <el-select v-model="filters.year" placeholder="招录年份" clearable @change="loadPlans">
              <el-option v-for="year in years" :key="year" :label="year" :value="year" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-select v-model="filters.type" placeholder="招录类型" clearable @change="loadPlans">
              <el-option label="流动站" value="mobile" />
              <el-option label="工作站" value="workstation" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-select v-model="filters.discipline" placeholder="学科" clearable @change="loadPlans">
              <el-option v-for="d in disciplines" :key="d" :label="d" :value="d" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-input v-model="filters.keyword" placeholder="搜索计划名称" clearable @keyup.enter="loadPlans">
              <template #append>
                <el-button @click="loadPlans">搜索</el-button>
              </template>
            </el-input>
          </el-col>
        </el-row>
      </div>

      <div class="plans-section">
        <el-card v-for="plan in plans" :key="plan.id" class="plan-card" shadow="hover">
          <template #header>
            <div class="card-header">
              <span class="plan-title">{{ plan.name }}</span>
              <el-tag :type="plan.type === 'mobile' ? 'primary' : 'success'">
                {{ plan.type === 'mobile' ? '流动站' : '工作站' }}
              </el-tag>
            </div>
          </template>
          <div class="plan-info">
            <p><strong>招录年份：</strong>{{ plan.year }}</p>
            <p><strong>报名时间：</strong>{{ plan.start_date }} 至 {{ plan.end_date }}</p>
            <p v-if="plan.description"><strong>计划说明：</strong>{{ plan.description }}</p>
          </div>
          <div class="card-actions">
            <el-button type="primary" @click="viewPlanDetail(plan)">查看详情</el-button>
          </div>
        </el-card>
        
        <el-empty v-if="plans.length === 0" description="暂无招录计划" />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { recruitmentApi } from '@/api'

const router = useRouter()
const plans = ref([])
const years = ref([])
const disciplines = ref([])
const filters = ref({
  year: null,
  type: null,
  discipline: null,
  keyword: ''
})

const loadPlans = async () => {
  try {
    const res = await recruitmentApi.getPublishedPlans(filters.value)
    plans.value = res.data || []
  } catch (error) {
    console.error('加载招录计划失败', error)
  }
}

const loadFilters = async () => {
  try {
    const res = await recruitmentApi.getPortalFilters()
    years.value = res.data?.years || []
    disciplines.value = res.data?.disciplines || []
  } catch (error) {
    console.error('加载筛选条件失败', error)
  }
}

const viewPlanDetail = (plan) => {
  router.push(`/portal/plan/${plan.id}`)
}

onMounted(() => {
  loadFilters()
  loadPlans()
})
</script>

<style scoped>
.portal-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.portal-header {
  padding: 60px 20px;
  text-align: center;
  color: white;
}

.portal-header h1 {
  font-size: 36px;
  margin-bottom: 10px;
}

.portal-header p {
  font-size: 18px;
  opacity: 0.9;
}

.portal-main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px 40px;
}

.filter-section {
  background: white;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 20px;
}

.plans-section {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
  gap: 20px;
}

.plan-card {
  transition: transform 0.3s;
}

.plan-card:hover {
  transform: translateY(-5px);
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.plan-title {
  font-size: 18px;
  font-weight: bold;
}

.plan-info {
  margin-bottom: 20px;
}

.plan-info p {
  margin: 8px 0;
  color: #606266;
}

.card-actions {
  text-align: right;
}
</style>
