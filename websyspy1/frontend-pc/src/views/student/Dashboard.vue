<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>欢迎使用研究生招生系统</span>
          </template>
          <div class="welcome-content">
            <h2>您好，{{ userStore.user.real_name }}！</h2>
            <p>欢迎使用研究生招生管理系统，请您仔细阅读招生相关通知，及时关注最新动态。</p>
            <p style="margin-top: 10px; color: #666;">
              当前时间：{{ new Date().toLocaleString() }}
            </p>
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>我的状态</span>
          </template>
          <el-descriptions :column="1" border>
            <el-descriptions-item label="报名状态">
              <el-tag type="success">未报名</el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="成绩状态">
              <el-tag type="info">暂无成绩</el-tag>
            </el-descriptions-item>
            <el-descriptions-item label="录取状态">
              <el-tag type="warning">待录取</el-tag>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <span>快捷入口</span>
          </template>
          <el-row :gutter="20">
            <el-col :span="6">
              <div class="quick-item" @click="$router.push('/student/admission-plans')">
                <el-icon class="quick-icon"><Document /></el-icon>
                <span>招生信息</span>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="quick-item" @click="$router.push('/student/tutors')">
                <el-icon class="quick-icon"><Avatar /></el-icon>
                <span>导师风采</span>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="quick-item" @click="$router.push('/student/application')">
                <el-icon class="quick-icon"><Edit /></el-icon>
                <span>报名申请</span>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="quick-item" @click="$router.push('/student/notices')">
                <el-icon class="quick-icon"><Bell /></el-icon>
                <span>通知公告</span>
              </div>
            </el-col>
          </el-row>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { useUserStore } from '@/store/user'

const userStore = useUserStore()
</script>

<style scoped>
.dashboard {
  padding: 10px;
}

.welcome-content h2 {
  margin-bottom: 15px;
  color: #333;
}

.welcome-content p {
  color: #666;
  line-height: 1.6;
}

.quick-item {
  text-align: center;
  padding: 30px 20px;
  cursor: pointer;
  border-radius: 8px;
  transition: all 0.3s;
}

.quick-item:hover {
  background: #f5f7fa;
  transform: translateY(-3px);
}

.quick-icon {
  font-size: 40px;
  color: #409EFF;
  margin-bottom: 10px;
}

.quick-item span {
  display: block;
  color: #333;
  font-size: 14px;
}
</style>
