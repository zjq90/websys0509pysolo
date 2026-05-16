<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon student-icon">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.studentCount }}</div>
              <div class="stat-label">学生总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon warning-icon">
              <el-icon><Warning /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.warningCount }}</div>
              <div class="stat-label">预警数量</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon unread-icon">
              <el-icon><Bell /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.unreadCount }}</div>
              <div class="stat-label">未读预警</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon process-icon">
              <el-icon><Tickets /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.processCount }}</div>
              <div class="stat-label">进行中流程</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card title="最近预警">
          <el-table :data="recentWarnings" style="width: 100%">
            <el-table-column prop="title" label="预警标题" />
            <el-table-column prop="category" label="分类" width="100">
              <template #default="{ row }">
                <el-tag :type="getCategoryType(row.category)">{{ row.category }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="student_name" label="学生" width="100" />
            <el-table-column prop="send_time" label="发送时间" width="180">
              <template #default="{ row }">
                {{ formatDate(row.send_time) }}
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card title="快捷操作">
          <div class="quick-actions">
            <el-button v-if="isAdmin" type="primary" @click="$router.push('/warning-items')">
              <el-icon><Setting /></el-icon>
              预警设置
            </el-button>
            <el-button v-if="isAdmin" type="success" @click="$router.push('/students')">
              <el-icon><UserFilled /></el-icon>
              学生管理
            </el-button>
            <el-button v-if="!isAdmin" type="primary" @click="$router.push('/student/warnings')">
              <el-icon><Bell /></el-icon>
              查看预警
            </el-button>
            <el-button v-if="!isAdmin" type="success" @click="$router.push('/student/progress')">
              <el-icon><List /></el-icon>
              查看进度
            </el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import request from '@/utils/request'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()

const stats = ref({
  studentCount: 0,
  warningCount: 0,
  unreadCount: 0,
  processCount: 0
})

const recentWarnings = ref([])

const isAdmin = computed(() => {
  return userStore.user?.role === 'admin' || userStore.user?.role === 'super_admin'
})

const getCategoryType = (category) => {
  const types = {
    '成绩': 'danger',
    '进度': 'warning',
    '论文': 'info'
  }
  return types[category] || 'primary'
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN')
}

const loadStats = async () => {
  try {
    const warnings = await request({ url: '/warning/records', method: 'get' })
    stats.value.warningCount = warnings.length || 0
    stats.value.unreadCount = warnings.filter(w => !w.is_read).length || 0
    recentWarnings.value = warnings.slice(0, 5)

    const processes = await request({ url: '/progress/processes', method: 'get' })
    stats.value.processCount = processes.filter(p => p.status === '进行中').length || 0

    const students = await request({ url: '/students', method: 'get' })
    stats.value.studentCount = students.length || 0
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

onMounted(() => {
  loadStats()
})
</script>

<style scoped>
.dashboard {
  padding: 0;
}

.stat-card {
  border: none;
}

.stat-content {
  display: flex;
  align-items: center;
  gap: 20px;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: #fff;
}

.student-icon {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.warning-icon {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.unread-icon {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.process-icon {
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
}

.stat-info {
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

.quick-actions {
  display: flex;
  flex-direction: column;
  gap: 15px;
  padding: 10px 0;
}

.quick-actions .el-button {
  height: 50px;
  font-size: 16px;
}
</style>
