<template>
  <div class="dashboard">
    <el-row :gutter="20" class="mb-20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon primary">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">总用户数</p>
              <p class="stat-value">{{ overview.total_users || 0 }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon success">
              <el-icon><Calendar /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">会议总数</p>
              <p class="stat-value">{{ overview.total_meetings || 0 }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon warning">
              <el-icon><Document /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">待审批请假</p>
              <p class="stat-value">{{ pendingLeaveCount }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon danger">
              <el-icon><Clock /></el-icon>
            </div>
            <div class="stat-info">
              <p class="stat-label">今日会议</p>
              <p class="stat-value">{{ todayMeetings.length }}</p>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20">
      <el-col :span="16">
        <el-card class="chart-card">
          <template #header>
            <span>考勤统计</span>
          </template>
          <div ref="attendanceChart" class="chart"></div>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card class="list-card">
          <template #header>
            <span>今日会议</span>
          </template>
          <div v-if="todayMeetings.length" class="meeting-list">
            <div v-for="meeting in todayMeetings" :key="meeting.id" class="meeting-item">
              <div class="meeting-name">{{ meeting.name }}</div>
              <div class="meeting-time">{{ meeting.start_time }}</div>
              <el-tag :type="meeting.has_checked_in ? 'success' : 'warning'" size="small">
                {{ meeting.has_checked_in ? '已打卡' : '未打卡' }}
              </el-tag>
            </div>
          </div>
          <el-empty v-else description="暂无今日会议" />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="mt-20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>我的考勤记录</span>
          </template>
          <el-table :data="myAttendance.slice(0, 10)" stripe>
            <el-table-column prop="meeting_name" label="会议名称" />
            <el-table-column prop="checkin_time" label="打卡时间" />
            <el-table-column prop="status" label="状态">
              <template #default="{ row }">
                <el-tag :type="getStatusType(row.status)" size="small">
                  {{ row.status }}
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>我的请假记录</span>
          </template>
          <el-table :data="myLeave.slice(0, 10)" stripe>
            <el-table-column prop="leave_type_name" label="请假类型" />
            <el-table-column prop="start_date" label="开始日期" />
            <el-table-column prop="end_date" label="结束日期" />
            <el-table-column prop="status" label="状态">
              <template #default="{ row }">
                <el-tag :type="getLeaveStatusType(row.status)" size="small">
                  {{ row.status }}
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import * as echarts from 'echarts'
import api from '@/utils/api'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const overview = ref({})
const todayMeetings = ref([])
const myAttendance = ref([])
const myLeave = ref([])
const attendanceChart = ref(null)

const pendingLeaveCount = computed(() => {
  return overview.value.leave_statistics?.find(s => s.status === '待审批')?.count || 0
})

const getStatusType = (status) => {
  const typeMap = {
    '正常': 'success',
    '迟到': 'warning',
    '早退': 'info',
    '缺勤': 'danger',
    '请假': 'primary'
  }
  return typeMap[status] || 'info'
}

const getLeaveStatusType = (status) => {
  const typeMap = {
    '待审批': 'warning',
    '已同意': 'success',
    '已拒绝': 'danger',
    '已销假': 'info'
  }
  return typeMap[status] || 'info'
}

const fetchData = async () => {
  try {
    if (authStore.isAdmin) {
      overview.value = await api.get('/statistics/overview')
    }
    todayMeetings.value = await api.get('/meetings/today')
    const attendanceRes = await api.get('/attendance/my-attendance', { params: { page_size: 100 } })
    myAttendance.value = attendanceRes.records || []
    const leaveRes = await api.get('/leave/my-leaves', { params: { page_size: 100 } })
    myLeave.value = leaveRes.leaves || []
  } catch (error) {
    console.error('获取数据失败:', error)
  }
}

const initChart = () => {
  if (!attendanceChart.value) return
  
  const chart = echarts.init(attendanceChart.value)
  
  const statusData = overview.value.attendance_statistics || []
  const data = statusData.map(item => ({
    value: item.count,
    name: item.status
  }))
  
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
            fontSize: 24,
            fontWeight: 'bold'
          }
        },
        labelLine: {
          show: false
        },
        data: data.length ? data : [
          { value: 1, name: '暂无数据' }
        ]
      }
    ]
  }
  
  chart.setOption(option)
  
  window.addEventListener('resize', () => {
    chart.resize()
  })
}

onMounted(() => {
  fetchData().then(() => {
    if (authStore.isAdmin) {
      initChart()
    }
  })
})
</script>

<style lang="scss" scoped>
.dashboard {
  .stat-card {
    .stat-content {
      display: flex;
      align-items: center;
      
      .stat-icon {
        width: 60px;
        height: 60px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-right: 20px;
        
        .el-icon {
          font-size: 28px;
          color: #fff;
        }
        
        &.primary {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        }
        &.success {
          background: linear-gradient(135deg, #42e695 0%, #3bb2b8 100%);
        }
        &.warning {
          background: linear-gradient(135deg, #f5af19 0%, #f12711 100%);
        }
        &.danger {
          background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
        }
      }
      
      .stat-info {
        .stat-label {
          color: #909399;
          font-size: 14px;
          margin-bottom: 8px;
        }
        .stat-value {
          font-size: 28px;
          font-weight: 600;
          color: #303133;
          margin: 0;
        }
      }
    }
  }
  
  .chart-card {
    .chart {
      height: 350px;
    }
  }
  
  .meeting-list {
    .meeting-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 0;
      border-bottom: 1px solid #f0f0f0;
      
      &:last-child {
        border-bottom: none;
      }
      
      .meeting-name {
        font-weight: 500;
        color: #303133;
      }
      
      .meeting-time {
        font-size: 13px;
        color: #909399;
      }
    }
  }
}
</style>
