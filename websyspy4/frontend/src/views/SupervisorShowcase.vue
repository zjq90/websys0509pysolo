<template>
  <div class="supervisor-showcase">
    <el-row :gutter="20">
      <el-col :span="8" v-for="supervisor in supervisors" :key="supervisor.id">
        <el-card class="supervisor-card" shadow="hover">
          <div class="card-content">
            <div class="avatar-wrapper">
              <el-avatar :size="80" class="avatar">
                {{ supervisor.user?.real_name?.charAt(0) }}
              </el-avatar>
            </div>
            <div class="info">
              <h3 class="name">{{ supervisor.user?.real_name }}</h3>
              <p class="title">{{ supervisor.title }}</p>
              <p class="department">{{ supervisor.department?.name }}</p>
              <p class="research">
                <span>研究方向：</span>
                {{ supervisor.research_direction }}
              </p>
            </div>
          </div>
          <div class="card-footer">
            <el-button type="primary" plain @click="handleViewDetail(supervisor)">
              查看详情
            </el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/request'

const supervisors = ref([])

const fetchSupervisors = async () => {
  try {
    const res = await api.get('/supervisors/showcase')
    supervisors.value = res
  } catch (error) {
    console.error('获取导师风采失败:', error)
  }
}

const handleViewDetail = (supervisor) => {
  ElMessage.info(`查看导师详情: ${supervisor.user?.real_name}`)
}

onMounted(() => {
  fetchSupervisors()
})
</script>

<style scoped lang="scss">
.supervisor-showcase {
  padding: 0;
}

.supervisor-card {
  margin-bottom: 20px;
  
  .card-content {
    text-align: center;
    padding: 20px 0;
    
    .avatar-wrapper {
      margin-bottom: 16px;
      
      .avatar {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        font-size: 32px;
        font-weight: 600;
      }
    }
    
    .info {
      .name {
        font-size: 20px;
        font-weight: 600;
        color: #303133;
        margin-bottom: 8px;
      }
      
      .title {
        font-size: 14px;
        color: #606266;
        margin-bottom: 4px;
      }
      
      .department {
        font-size: 14px;
        color: #909399;
        margin-bottom: 12px;
      }
      
      .research {
        font-size: 13px;
        color: #606266;
        line-height: 1.6;
        text-align: left;
        
        span {
          font-weight: 600;
          color: #303133;
        }
      }
    }
  }
  
  .card-footer {
    border-top: 1px solid #ebeef5;
    padding-top: 16px;
    text-align: center;
  }
}
</style>
