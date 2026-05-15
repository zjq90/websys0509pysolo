<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon supervisor">
              <el-icon><UserFilled /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.supervisors }}</div>
              <div class="stat-label">导师总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon student">
              <el-icon><Avatar /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.students }}</div>
              <div class="stat-label">学生总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon selection">
              <el-icon><Connection /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.supervisions }}</div>
              <div class="stat-label">指导关系</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon defense">
              <el-icon><Document /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.defenses }}</div>
              <div class="stat-label">答辩记录</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>快捷操作</span>
            </div>
          </template>
          <el-space wrap>
            <el-button type="primary" @click="$router.push('/supervisors/showcase')">
              <el-icon><UserFilled /></el-icon>
              查看导师风采
            </el-button>
            <el-button v-if="userRole === 'student'" type="success" @click="$router.push('/selection/apply')">
              <el-icon><Plus /></el-icon>
              申请导师
            </el-button>
            <el-button v-if="userRole === 'student'" type="warning" @click="$router.push('/defenses/apply')">
              <el-icon><DocumentAdd /></el-icon>
              申请答辩
            </el-button>
            <el-button v-if="userRole === 'admin'" type="primary" @click="$router.push('/users')">
              <el-icon><Setting /></el-icon>
              用户管理
            </el-button>
          </el-space>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>系统公告</span>
            </div>
          </template>
          <el-timeline>
            <el-timeline-item timestamp="2024-01-15" placement="top">
              <el-card>
                <h4>系统上线通知</h4>
                <p>研究生管理系统正式上线，欢迎使用！</p>
              </el-card>
            </el-timeline-item>
            <el-timeline-item timestamp="2024-01-10" placement="top">
              <el-card>
                <h4>导师遴选开始</h4>
                <p>2024年度导师遴选工作已启动，请同学们积极参与。</p>
              </el-card>
            </el-timeline-item>
          </el-timeline>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useUserStore } from '@/stores/user'
import api from '@/utils/request'

const userStore = useUserStore()
const userRole = computed(() => userStore.userRole)

const stats = ref({
  supervisors: 0,
  students: 0,
  supervisions: 0,
  defenses: 0
})

const fetchStats = async () => {
  try {
    const [supervisors, students, supervisions, defenses] = await Promise.all([
      api.get('/supervisors'),
      api.get('/students'),
      api.get('/selection/supervisions'),
      api.get('/defenses')
    ])
    stats.value.supervisors = supervisors.length
    stats.value.students = students.length
    stats.value.supervisions = supervisions.length
    stats.value.defenses = defenses.length
  } catch (error) {
    console.error('获取统计数据失败:', error)
  }
}

onMounted(() => {
  fetchStats()
})
</script>

<style scoped lang="scss">
.dashboard {
  padding: 0;
}

.stat-card {
  .stat-content {
    display: flex;
    align-items: center;
    gap: 16px;
  }
  
  .stat-icon {
    width: 60px;
    height: 60px;
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28px;
    color: white;
    
    &.supervisor {
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    &.student {
      background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    }
    
    &.selection {
      background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    
    &.defense {
      background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    }
  }
  
  .stat-info {
    .stat-number {
      font-size: 28px;
      font-weight: 700;
      color: #303133;
    }
    
    .stat-label {
      font-size: 14px;
      color: #909399;
      margin-top: 4px;
    }
  }
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
}
</style>
