<template>
  <div class="page-container">
    <el-row :gutter="20" class="stats-row">
      <el-col :span="6">
        <div class="card stats-card">
          <el-icon class="icon" :color="'#409eff'"><Document /></el-icon>
          <div class="number" style="color: #409eff">{{ overview.total_achievements }}</div>
          <div class="label">成果总数</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="card stats-card">
          <el-icon class="icon" :color="'#67c23a'"><CircleCheck /></el-icon>
          <div class="number" style="color: #67c23a">{{ overview.approved_count }}</div>
          <div class="label">已通过</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="card stats-card">
          <el-icon class="icon" :color="'#e6a23c'"><Clock /></el-icon>
          <div class="number" style="color: #e6a23c">{{ overview.pending_count }}</div>
          <div class="label">待审批</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="card stats-card">
          <el-icon class="icon" :color="'#f56c6c'"><CloseCircle /></el-icon>
          <div class="number" style="color: #f56c6c">{{ overview.rejected_count }}</div>
          <div class="label">已拒绝</div>
        </div>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" class="chart-row">
      <el-col :span="12">
        <div class="card">
          <div class="chart-title">成果类型分布</div>
          <div ref="typeChartRef" class="chart-container"></div>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="card">
          <div class="chart-title">部门分布</div>
          <div ref="deptChartRef" class="chart-container"></div>
        </div>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" class="table-row">
      <el-col :span="12">
        <div class="card">
          <div class="section-title">最新成果</div>
          <el-table :data="recentAchievements" v-loading="loading" size="small">
            <el-table-column prop="title" label="成果名称" min-width="150" />
            <el-table-column prop="achievement_type.name" label="类型" width="120" />
            <el-table-column label="状态" width="100">
              <template #default="{ row }">
                <span :class="['status-tag', `status-${row.status}`]">
                  {{ statusText[row.status] }}
                </span>
              </template>
            </el-table-column>
            <el-table-column prop="application_time" label="申请时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.application_time) }}
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="card">
          <div class="section-title">待办审批</div>
          <el-table :data="pendingApprovals" v-loading="loading" size="small">
            <el-table-column prop="title" label="申请名称" min-width="150" />
            <el-table-column prop="applicant.full_name" label="申请人" width="100" />
            <el-table-column label="当前步骤" width="100">
              <template #default="{ row }">
                {{ row.current_step }} / {{ row.total_steps }}
              </template>
            </el-table-column>
            <el-table-column prop="application_time" label="申请时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.application_time) }}
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { useRouter } from 'vue-router'
import * as echarts from 'echarts'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { achievementApi, workflowApi, statisticsApi } from '@/api'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const typeChartRef = ref(null)
const deptChartRef = ref(null)

const overview = ref({
  total_achievements: 0,
  approved_count: 0,
  pending_count: 0,
  rejected_count: 0,
  by_department: [],
  by_type: []
})

const recentAchievements = ref([])
const pendingApprovals = ref([])

const statusText = {
  pending: '待审批',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

function initTypeChart() {
  if (!typeChartRef.value) return
  
  const chart = echarts.init(typeChartRef.value)
  const data = overview.value.by_type.map(item => ({
    name: item.name,
    value: item.count
  }))
  
  const option = {
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left'
    },
    series: [
      {
        type: 'pie',
        radius: ['40%', '70%'],
        center: ['60%', '50%'],
        avoidLabelOverlap: false,
        itemStyle: {
          borderRadius: 10,
          borderColor: '#fff',
          borderWidth: 2
        },
        label: {
          show: true,
          formatter: '{b}\n{d}%'
        },
        data: data
      }
    ]
  }
  
  chart.setOption(option)
  
  window.addEventListener('resize', () => chart.resize())
}

function initDeptChart() {
  if (!deptChartRef.value) return
  
  const chart = echarts.init(deptChartRef.value)
  const data = overview.value.by_department
  
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(item => item.name)
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        type: 'bar',
        data: data.map(item => item.count),
        itemStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: '#83bff6' },
            { offset: 1, color: '#188df0' }
          ])
        },
        label: {
          show: true,
          position: 'top',
          formatter: '{c}'
        }
      }
    ]
  }
  
  chart.setOption(option)
  
  window.addEventListener('resize', () => chart.resize())
}

async function loadData() {
  loading.value = true
  try {
    const [overviewRes, achievementsRes, approvalsRes] = await Promise.all([
      statisticsApi.getOverview(),
      achievementApi.getList({ limit: 5 }),
      userStore.isAdmin ? workflowApi.getPendingApprovals() : Promise.resolve([])
    ])
    
    overview.value = overviewRes
    recentAchievements.value = achievementsRes
    pendingApprovals.value = approvalsRes
    
    await nextTick()
    initTypeChart()
    initDeptChart()
  } catch (error) {
    console.error('Load data error:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadData()
})
</script>

<style scoped lang="scss">
.stats-row {
  margin-bottom: 20px;
  
  .icon {
    font-size: 36px;
    margin-bottom: 10px;
  }
}

.chart-row {
  margin-bottom: 20px;
  
  .chart-title {
    font-size: 16px;
    font-weight: 600;
    color: #303133;
    margin-bottom: 15px;
  }
}

.table-row {
  .section-title {
    font-size: 16px;
    font-weight: 600;
    color: #303133;
    margin-bottom: 15px;
  }
}
</style>
