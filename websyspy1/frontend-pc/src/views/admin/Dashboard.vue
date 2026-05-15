<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon user-icon">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.users }}</div>
              <div class="stat-label">用户总数</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon dept-icon">
              <el-icon><OfficeBuilding /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.departments }}</div>
              <div class="stat-label">院系数量</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon major-icon">
              <el-icon><Reading /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.majors }}</div>
              <div class="stat-label">专业数量</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon app-icon">
              <el-icon><Document /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-number">{{ stats.applications }}</div>
              <div class="stat-label">报名申请</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>快捷操作</span>
          </template>
          <el-button type="primary" @click="$router.push('/admin/admission-plans')">
            <el-icon><Plus /></el-icon>
            发布招生计划
          </el-button>
          <el-button type="success" @click="$router.push('/admin/applications')">
            <el-icon><Check /></el-icon>
            审核报名申请
          </el-button>
          <el-button type="warning" @click="$router.push('/admin/notices')">
            <el-icon><Bell /></el-icon>
            发布通知公告
          </el-button>
          <el-button type="info" @click="$router.push('/admin/faqs')">
            <el-icon><ChatDotRound /></el-icon>
            回复学生咨询
          </el-button>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>系统信息</span>
          </template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="当前用户">{{ userStore.user.real_name }}</el-descriptions-item>
            <el-descriptions-item label="用户角色">管理员</el-descriptions-item>
            <el-descriptions-item label="登录时间">{{ new Date().toLocaleString() }}</el-descriptions-item>
            <el-descriptions-item label="系统版本">v1.0.0</el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useUserStore } from '@/store/user'

const userStore = useUserStore()

const stats = reactive({
  users: 156,
  departments: 8,
  majors: 32,
  applications: 89
})
</script>

<style scoped>
.dashboard {
  padding: 10px;
}

.stat-card {
  cursor: pointer;
  transition: all 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
}

.stat-content {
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
  font-size: 30px;
  color: white;
  margin-right: 20px;
}

.user-icon {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.dept-icon {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.major-icon {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.app-icon {
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
}

.stat-info {
  flex: 1;
}

.stat-number {
  font-size: 28px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 14px;
  color: #999;
  margin-top: 5px;
}
</style>
