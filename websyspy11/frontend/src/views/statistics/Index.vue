<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">统计报表</h2>
    </div>
    
    <el-row :gutter="20" style="margin-bottom: 20px;">
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-icon" style="background: #409eff;">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.total_users || 0 }}</div>
              <div class="stat-label">总用户数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-icon" style="background: #67c23a;">
              <el-icon><Calendar /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.total_meetings || 0 }}</div>
              <div class="stat-label">会议总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-icon" style="background: #e6a23c;">
              <el-icon><Clock /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.total_attendance || 0 }}</div>
              <div class="stat-label">打卡总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div class="stat-card">
            <div class="stat-icon" style="background: #f56c6c;">
              <el-icon><Tickets /></el-icon>
            </div>
            <div class="stat-content">
              <div class="stat-value">{{ stats.total_leaves || 0 }}</div>
              <div class="stat-label">请假总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-card style="margin-bottom: 20px;">
      <template #header>
        <span>考勤状态分布</span>
      </template>
      <div ref="chartRef" style="height: 400px;"></div>
    </el-card>
    
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>导出数据</span>
          </template>
          <el-form label-width="100px">
            <el-form-item label="导出类型">
              <el-radio-group v-model="exportType">
                <el-radio label="attendance">考勤记录</el-radio>
                <el-radio label="leave">请假记录</el-radio>
              </el-radio-group>
            </el-form-item>
            <el-form-item label="格式">
              <el-radio-group v-model="exportFormat">
                <el-radio label="excel">Excel</el-radio>
                <el-radio label="csv">CSV</el-radio>
              </el-radio-group>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="exportData" :loading="exporting" :icon="Download">
                导出
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>科室考勤统计</span>
          </template>
          <el-table :data="deptStats" stripe>
            <el-table-column prop="department" label="科室" />
            <el-table-column prop="total" label="总人数" align="center" />
            <el-table-column prop="normal_count" label="正常打卡" align="center">
              <template #default="{ row }">
                {{ row.normal_count || 0 }} ({{ ((row.normal_count || 0) / (row.total || 1) * 100).toFixed(1) }}%)
              </template>
            </el-table-column>
            <el-table-column prop="late_count" label="迟到" align="center">
              <template #default="{ row }">
                {{ row.late_count || 0 }}
              </template>
            </el-table-column>
            <el-table-column prop="absence_count" label="缺勤" align="center">
              <template #default="{ row }">
                {{ row.absence_count || 0 }}
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { ElMessage } from 'element-plus'
import { User, Calendar, Clock, Tickets, Download } from '@element-plus/icons-vue'
import * as echarts from 'echarts'
import api from '@/utils/api'

const chartRef = ref(null)
const stats = ref({})
const deptStats = ref([])
const exportType = ref('attendance')
const exportFormat = ref('excel')
const exporting = ref(false)

let chart = null

const initChart = () => {
  if (!chartRef.value) return
  
  chart = echarts.init(chartRef.value)
  
  const option = {
    tooltip: {
      trigger: 'item'
    },
    legend: {
      top: '5%',
      left: 'center'
    },
    series: [
      {
        name: '考勤状态',
        type: 'pie',
        radius: ['40%', '70%'],
        avoidLabelOverlap: false,
        itemStyle: {
          borderRadius: 10,
          borderColor: '#fff',
          borderWidth: 2
        },
        label: {
          show: false,
          position: 'center'
        },
        emphasis: {
          label: {
            show: true,
            fontSize: 20,
            fontWeight: 'bold'
          }
        },
        labelLine: {
          show: false
        },
        data: [
          { value: stats.value.normal || 0, name: '正常', itemStyle: { color: '#67c23a' } },
          { value: stats.value.late || 0, name: '迟到', itemStyle: { color: '#e6a23c' } },
          { value: stats.value.absence || 0, name: '缺勤', itemStyle: { color: '#f56c6c' } },
          { value: stats.value.leave || 0, name: '请假', itemStyle: { color: '#909399' } }
        ]
      }
    ]
  }
  
  chart.setOption(option)
}

const fetchStats = async () => {
  try {
    const res = await api.get('/statistics/summary')
    stats.value = res.data
    deptStats.value = res.data.by_department || []
    
    await nextTick()
    initChart()
  } catch (e) {
    console.error(e)
  }
}

const exportData = async () => {
  exporting.value = true
  try {
    const endpoint = exportType.value === 'attendance' 
      ? '/statistics/export' 
      : '/statistics/export-leave'
    
    const res = await api.get(endpoint, {
      params: { export_format: exportFormat.value },
      responseType: 'blob'
    })
    
    const ext = exportFormat.value === 'excel' ? 'xlsx' : 'csv'
    const typeName = exportType.value === 'attendance' ? '考勤记录' : '请假记录'
    const url = window.URL.createObjectURL(new Blob([res.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `${typeName}_${new Date().toISOString().slice(0, 10)}.${ext}`)
    document.body.appendChild(link)
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)
    
    ElMessage.success('导出成功')
  } catch (e) {
    ElMessage.error('导出失败')
  } finally {
    exporting.value = false
  }
}

onMounted(() => {
  fetchStats()
  
  window.addEventListener('resize', () => {
    chart?.resize()
  })
})
</script>

<style scoped>
.stat-card {
  display: flex;
  align-items: center;
}
.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 15px;
  color: white;
  font-size: 28px;
}
.stat-content {
  flex: 1;
}
.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #303133;
}
.stat-label {
  font-size: 14px;
  color: #909399;
  margin-top: 5px;
}
</style>
