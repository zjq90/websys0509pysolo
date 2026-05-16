<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">数据统计分析</span>
    </div>
    
    <el-row :gutter="20">
      <el-col :span="24">
        <div style="margin-bottom: 20px">
          <h3>招生趋势分析</h3>
          <div ref="enrollmentChart" style="height: 400px"></div>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="12">
        <div style="margin-bottom: 20px">
          <h3>学科学生分布</h3>
          <div ref="disciplineChart" style="height: 350px"></div>
        </div>
      </el-col>
      <el-col :span="12">
        <div style="margin-bottom: 20px">
          <h3>学生状态统计</h3>
          <div ref="studentStatsChart" style="height: 350px"></div>
        </div>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="24">
        <h3>历年招生数据详情</h3>
        <el-table :data="enrollmentData" border style="width: 100%; margin-top: 15px">
          <el-table-column prop="year" label="年份" width="100" />
          <el-table-column prop="discipline" label="学科" width="200" />
          <el-table-column prop="plan_count" label="计划招生" width="120" />
          <el-table-column prop="actual_count" label="实际招生" width="120" />
          <el-table-column prop="admitted_count" label="录取人数" width="120" />
        </el-table>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { statisticsAPI } from '@/api'
import * as echarts from 'echarts'

const statistics = ref({})
const enrollmentData = ref([])
const enrollmentChart = ref(null)
const disciplineChart = ref(null)
const studentStatsChart = ref(null)

const loadStatistics = async () => {
  try {
    const res = await statisticsAPI.getOverview()
    statistics.value = res.data
    const enrollRes = await statisticsAPI.getEnrollmentStats()
    enrollmentData.value = enrollRes.data
    renderCharts()
  } catch (error) {
    ElMessage.error('加载数据失败')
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
        { name: '计划招生', type: 'bar', data: data.map(d => d.plan_count) },
        { name: '实际招生', type: 'bar', data: data.map(d => d.actual_count) },
        { name: '录取人数', type: 'line', data: data.map(d => d.admitted_count) }
      ]
    })
  }

  if (disciplineChart.value) {
    const chart = echarts.init(disciplineChart.value)
    const data = statistics.value.discipline_distribution || []
    chart.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'pie',
        radius: '60%',
        data: data.map(d => ({ name: d.name, value: d.student_count }))
      }]
    })
  }

  if (studentStatsChart.value) {
    const chart = echarts.init(studentStatsChart.value)
    const data = statistics.value.graduation_statistics || []
    chart.setOption({
      tooltip: { trigger: 'item' },
      series: [{
        type: 'funnel',
        left: '10%',
        width: '80%',
        label: { position: 'inside' },
        data: data.map(d => ({ name: d.status, value: d.count }))
      }]
    })
  }
}

onMounted(() => {
  loadStatistics()
})
</script>
