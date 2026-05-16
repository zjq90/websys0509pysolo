<template>
  <div class="dashboard">
    <el-row :gutter="20" style="margin-bottom: 20px">
      <el-col :span="6">
        <div class="stat-card">
          <div class="number">{{ statistics.total_students || 0 }}</div>
          <div class="label">学生总数</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="stat-card" style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%)">
          <div class="number">{{ statistics.total_disciplines || 0 }}</div>
          <div class="label">学科数量</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="stat-card" style="background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%)">
          <div class="number">{{ statistics.total_theses || 0 }}</div>
          <div class="label">论文总数</div>
        </div>
      </el-col>
      <el-col :span="6">
        <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%)">
          <div class="number">{{ pendingReviews }}</div>
          <div class="label">待评审论文</div>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <div class="page-container">
          <div class="page-header">
            <span class="page-title">招生趋势</span>
          </div>
          <div ref="enrollmentChart" style="height: 350px"></div>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="page-container">
          <div class="page-header">
            <span class="page-title">学科分布</span>
          </div>
          <div ref="disciplineChart" style="height: 350px"></div>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <div class="page-container">
          <div class="page-header">
            <span class="page-title">评审状态统计</span>
          </div>
          <div ref="reviewChart" style="height: 300px"></div>
        </div>
      </el-col>
      <el-col :span="12">
        <div class="page-container">
          <div class="page-header">
            <span class="page-title">学生状态分布</span>
          </div>
          <div ref="studentChart" style="height: 300px"></div>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { statisticsAPI } from '@/api'
import * as echarts from 'echarts'

const statistics = ref({})
const pendingReviews = ref(0)
const enrollmentChart = ref(null)
const disciplineChart = ref(null)
const reviewChart = ref(null)
const studentChart = ref(null)

const loadStatistics = async () => {
  try {
    const res = await statisticsAPI.getOverview()
    statistics.value = res.data
    pendingReviews.value = res.data.review_statistics?.find(r => r.status === '待评审')?.count || 0
    renderCharts()
  } catch (error) {
    console.error('加载统计数据失败', error)
  }
}

const renderCharts = () => {
  if (enrollmentChart.value) {
    const chart = echarts.init(enrollmentChart.value)
    const data = statistics.value.enrollment_trend || []
    chart.setOption({
      tooltip: { trigger: 'axis' },
      legend: { data: ['计划招生', '实际招生', '录取人数'] },
      xAxis: { type: 'category', data: data.map(d => d.year) },
      yAxis: { type: 'value' },
      series: [
        { name: '计划招生', type: 'line', data: data.map(d => d.plan_count) },
        { name: '实际招生', type: 'line', data: data.map(d => d.actual_count) },
        { name: '录取人数', type: 'line', data: data.map(d => d.admitted_count) }
      ]
    })
  }

  if (disciplineChart.value) {
    const chart = echarts.init(disciplineChart.value)
    const data = statistics.value.discipline_distribution || []
    chart.setOption({
      tooltip: { trigger: 'item' },
      legend: { bottom: '0' },
      series: [{
        type: 'pie',
        radius: ['40%', '70%'],
        data: data.map(d => ({ name: d.name, value: d.student_count }))
      }]
    })
  }

  if (reviewChart.value) {
    const chart = echarts.init(reviewChart.value)
    const data = statistics.value.review_statistics || []
    chart.setOption({
      tooltip: { trigger: 'item' },
      xAxis: { type: 'category', data: data.map(d => d.status) },
      yAxis: { type: 'value' },
      series: [{
        type: 'bar',
        data: data.map(d => d.count),
        itemStyle: { color: '#409eff' }
      }]
    })
  }

  if (studentChart.value) {
    const chart = echarts.init(studentChart.value)
    const data = statistics.value.graduation_statistics || []
    chart.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie',
        data: data.map(d => ({ name: d.status, value: d.count }))
      }]
    })
  }
}

onMounted(() => {
  loadStatistics()
})
</script>

<style scoped>
.dashboard {
  padding: 0;
}
</style>
