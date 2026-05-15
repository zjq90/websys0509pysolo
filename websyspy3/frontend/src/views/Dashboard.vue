<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #409EFF">
              <el-icon :size="30"><User /></el-icon>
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
            <div class="stat-icon" style="background: #67C23A">
              <el-icon :size="30"><Reading /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.courseCount }}</div>
              <div class="stat-label">课程总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #E6A23C">
              <el-icon :size="30"><Document /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.programCount }}</div>
              <div class="stat-label">培养方案</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon" style="background: #F56C6C">
              <el-icon :size="30"><Files /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.thesisCount }}</div>
              <div class="stat-label">论文总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 20px">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>快捷操作</span>
          </template>
          <div class="quick-actions">
            <el-button type="primary" @click="$router.push('/training-programs')">
              <el-icon><Document /></el-icon> 查看培养方案
            </el-button>
            <el-button type="success" @click="$router.push('/personal-plan')">
              <el-icon><Tickets /></el-icon> 个人培养计划
            </el-button>
            <el-button type="warning" @click="$router.push('/grades')">
              <el-icon><Star /></el-icon> 成绩管理
            </el-button>
            <el-button type="danger" @click="$router.push('/thesis')">
              <el-icon><Files /></el-icon> 论文管理
            </el-button>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>系统信息</span>
          </template>
          <div class="system-info">
            <p><strong>系统名称：</strong>研究生培养管理系统</p>
            <p><strong>当前用户：</strong>{{ user.real_name }}</p>
            <p><strong>用户角色：</strong>{{ roleText }}</p>
            <p><strong>登录时间：</strong>{{ loginTime }}</p>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const userStore = useUserStore()

const user = computed(() => userStore.user)
const stats = ref({
  studentCount: 0,
  courseCount: 0,
  programCount: 0,
  thesisCount: 0
})

const loginTime = new Date().toLocaleString()

const roleText = computed(() => {
  const roleMap = {
    admin: '管理员',
    student: '学生',
    teacher: '导师',
    department_admin: '院系管理员'
  }
  return roleMap[user.value.role] || user.value.role
})

const loadStats = async () => {
  try {
    const [students, courses, programs, theses] = await Promise.all([
      request.get('/students?limit=1'),
      request.get('/courses?limit=1'),
      request.get('/training-programs?limit=1'),
      request.get('/theses?limit=1')
    ])
    stats.value.studentCount = students.length || 0
    stats.value.courseCount = courses.length || 0
    stats.value.programCount = programs.length || 0
    stats.value.thesisCount = theses.length || 0
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

onMounted(() => {
  loadStats()
})
</script>

<style scoped>
.stat-card {
  cursor: pointer;
  transition: all 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.stat-content {
  display: flex;
  align-items: center;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  margin-right: 20px;
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 14px;
  color: #999;
  margin-top: 5px;
}

.quick-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.quick-actions .el-button {
  flex: 1;
  min-width: 140px;
}

.system-info p {
  margin: 10px 0;
  color: #666;
}
</style>
