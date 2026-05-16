
<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon student">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.totalStudents }}</div>
              <div class="stat-label">学生总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon master">
              <el-icon><School /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.masterStudents }}</div>
              <div class="stat-label">硕士研究生</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon doctor">
              <el-icon><Medal /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.doctorStudents }}</div>
              <div class="stat-label">博士研究生</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon user">
              <el-icon><UserFilled /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.totalUsers }}</div>
              <div class="stat-label">系统用户</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card title="快捷操作">
          <div class="quick-actions">
            <el-button type="primary" @click="$router.push('/students/import')">
              <el-icon><Upload /></el-icon>
              批量导入学生
            </el-button>
            <el-button type="success" @click="$router.push('/students/export')">
              <el-icon><Download /></el-icon>
              批量导出学生
            </el-button>
            <el-button type="warning" @click="$router.push('/students')">
              <el-icon><Edit /></el-icon>
              管理学生信息
            </el-button>
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card title="系统信息">
          <div class="system-info">
            <el-descriptions :column="1" border>
              <el-descriptions-item label="系统名称">研究生后台管理系统</el-descriptions-item>
              <el-descriptions-item label="版本号">1.0.0</el-descriptions-item>
              <el-descriptions-item label="后端框架">FastAPI + SQLite</el-descriptions-item>
              <el-descriptions-item label="前端框架">Vue 3 + Element Plus</el-descriptions-item>
            </el-descriptions>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { getStudents } from '@/api/students'

const stats = ref({
  totalStudents: 0,
  masterStudents: 0,
  doctorStudents: 0,
  totalUsers: 2
})

onMounted(async () => {
  try {
    const res = await getStudents({ page_size: 1000 })
    const students = res.data.data
    
    stats.value.totalStudents = students.length
    stats.value.masterStudents = students.filter(s => s.student_type === '硕士').length
    stats.value.doctorStudents = students.filter(s => s.student_type === '博士').length
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
})
</script>

<style scoped lang="scss">
.stat-card {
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
    
    &.student {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    &.master {
      background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    &.doctor {
      background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    
    &.user {
      background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    }
  }
  
  .stat-info {
    .stat-value {
      font-size: 28px;
      font-weight: 600;
      color: #333;
    }
    
    .stat-label {
      font-size: 14px;
      color: #999;
      margin-top: 5px;
    }
  }
}

.quick-actions {
  display: flex;
  flex-direction: column;
  gap: 15px;
  
  .el-button {
    height: 50px;
    font-size: 16px;
  }
}

.system-info {
  :deep(.el-descriptions__label) {
    width: 120px;
  }
}
</style>
