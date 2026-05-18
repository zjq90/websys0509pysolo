<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">个人中心</h2>
    </div>
    
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card>
          <div class="profile-card">
            <div class="avatar">
              <el-avatar :size="100" :src="userInfo.avatar">
                {{ userInfo.name?.charAt(0) || 'U' }}
              </el-avatar>
            </div>
            <h3 class="username">{{ userInfo.name }}</h3>
            <el-tag :type="userInfo.user_type === '管理员' ? 'danger' : 'primary'" size="large">
              {{ userInfo.user_type }}
            </el-tag>
            <div class="info-item">
              <span class="label">学号：</span>
              <span class="value">{{ userInfo.student_id }}</span>
            </div>
            <div class="info-item" v-if="userInfo.department">
              <span class="label">科室：</span>
              <span class="value">{{ userInfo.department }}</span>
            </div>
            <div class="info-item" v-if="userInfo.grade">
              <span class="label">年级：</span>
              <span class="value">{{ userInfo.grade }}</span>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <el-col :span="16">
        <el-card style="margin-bottom: 20px;">
          <template #header>
            <span>基本信息</span>
          </template>
          
          <el-form :model="userInfo" label-width="100px">
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="姓名">
                  <el-input v-model="userInfo.name" disabled />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="学号">
                  <el-input v-model="userInfo.student_id" disabled />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="邮箱">
                  <el-input v-model="userInfo.email" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="手机号">
                  <el-input v-model="userInfo.phone" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="科室">
                  <el-input v-model="userInfo.department" disabled />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="年级">
                  <el-input v-model="userInfo.grade" disabled />
                </el-form-item>
              </el-col>
            </el-row>
            <el-form-item>
              <el-button type="primary">保存修改</el-button>
            </el-form-item>
          </el-form>
        </el-card>
        
        <el-card>
          <template #header>
            <span>我的考勤统计</span>
          </template>
          
          <el-row :gutter="20">
            <el-col :span="6">
              <div class="mini-stat">
                <div class="mini-stat-value" style="color: #67c23a;">{{ myStats.normal || 0 }}</div>
                <div class="mini-stat-label">正常打卡</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="mini-stat">
                <div class="mini-stat-value" style="color: #e6a23c;">{{ myStats.late || 0 }}</div>
                <div class="mini-stat-label">迟到</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="mini-stat">
                <div class="mini-stat-value" style="color: #f56c6c;">{{ myStats.absence || 0 }}</div>
                <div class="mini-stat-label">缺勤</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="mini-stat">
                <div class="mini-stat-value" style="color: #909399;">{{ myStats.leave || 0 }}</div>
                <div class="mini-stat-label">请假</div>
              </div>
            </el-col>
          </el-row>
          
          <div style="margin-top: 20px; text-align: center;">
            <div style="font-size: 48px; color: #409eff; font-weight: bold;">
              {{ attendanceRate }}%
            </div>
            <div style="color: #909399; margin-top: 5px;">出勤率</div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import api from '@/utils/api'

const authStore = useAuthStore()

const userInfo = ref({
  name: authStore.user?.name || '',
  student_id: authStore.user?.student_id || '',
  user_type: authStore.user?.user_type || '学生',
  email: authStore.user?.email || '',
  phone: authStore.user?.phone || '',
  department: authStore.user?.department || '',
  grade: authStore.user?.grade || '',
  avatar: ''
})

const myStats = ref({
  normal: 0,
  late: 0,
  absence: 0,
  leave: 0
})

const attendanceRate = computed(() => {
  const total = myStats.value.normal + myStats.value.late + myStats.value.absence + myStats.value.leave
  if (total === 0) return 0
  return ((myStats.value.normal / total) * 100).toFixed(1)
})

const fetchMyStats = async () => {
  try {
    const res = await api.get('/statistics/my')
    if (res.data) {
      myStats.value = res.data
    }
  } catch (e) {
    console.error(e)
  }
}

onMounted(() => {
  fetchMyStats()
})
</script>

<style scoped>
.profile-card {
  text-align: center;
  padding: 20px 0;
}
.avatar {
  margin-bottom: 20px;
}
.username {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 15px;
}
.info-item {
  margin: 10px 0;
  text-align: left;
  padding: 0 20px;
}
.info-item .label {
  color: #909399;
  display: inline-block;
  width: 60px;
}
.info-item .value {
  color: #303133;
}
.mini-stat {
  text-align: center;
  padding: 20px 0;
  background: #f5f7fa;
  border-radius: 8px;
}
.mini-stat-value {
  font-size: 32px;
  font-weight: bold;
}
.mini-stat-label {
  color: #909399;
  margin-top: 5px;
}
</style>
