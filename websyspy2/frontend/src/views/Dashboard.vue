<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #409eff;">
              <el-icon :size="30"><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics.total_students || 0 }}</div>
              <div class="stat-label">学生总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #67c23a;">
              <el-icon :size="30"><DocumentChecked /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics.registered || 0 }}</div>
              <div class="stat-label">已注册</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #e6a23c;">
              <el-icon :size="30"><Money /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics.paid || 0 }}</div>
              <div class="stat-label">已缴费</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #f56c6c;">
              <el-icon :size="30"><Warning /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics.arrears || 0 }}</div>
              <div class="stat-label">欠费人数</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card title="按学院分布">
          <div ref="collegeChart" style="height: 300px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card title="按专业分布">
          <div ref="majorChart" style="height: 300px;"></div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '@/utils/api'
import { useAuthStore } from '@/stores/auth'
import * as echarts from 'echarts'
import { User, DocumentChecked, Money, Warning } from '@element-plus/icons-vue'

const authStore = useAuthStore()
const statistics = ref({})
const collegeChart = ref()
const majorChart = ref()

const loadStatistics = async () => {
  if (authStore.user?.role === 'admin') {
    try {
      const response = await api.get('/students/statistics/summary')
      statistics.value = response.data
      renderCharts()
    } catch (error) {
      console.error('加载统计数据失败', error)
    }
  } else {
    statistics.value = {
      total_students: '-',
      registered: '-',
      paid: '-',
      arrears: '-'
    }
  }
}

const renderCharts = () => {
  if (!collegeChart.value || !majorChart.value) return

  const collegeData = Object.entries(statistics.value.by_college || {}).map(([name, value]) => ({ name, value }))
  const majorData = Object.entries(statistics.value.by_major || {}).map(([name, value]) => ({ name, value }))

  const collegeEchart = echarts.init(collegeChart.value)
  collegeEchart.setOption({
    tooltip: { trigger: 'item' },
    series: [{
      type: 'pie',
      radius: '60%',
      data: collegeData.length ? collegeData : [{ name: '暂无数据', value: 1 }],
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  })

  const majorEchart = echarts.init(majorChart.value)
  majorEchart.setOption({
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: majorData.map(d => d.name)
    },
    yAxis: {
      type: 'value'
    },
    series: [{
      type: 'bar',
      data: majorData.map(d => d.value),
      itemStyle: {
        color: '#409eff'
      }
    }]
  })
}

onMounted(() => {
  loadStatistics()
})
</script>

<style scoped>
.dashboard {
  padding: 0;
}

.stat-card {
  cursor: pointer;
  transition: all 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.1);
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 15px;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: 600;
  color: #303133;
}

.stat-label {
  font-size: 14px;
  color: #909399;
  margin-top: 5px;
}
</style>
