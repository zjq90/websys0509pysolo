<template>
  <el-container class="layout-container">
    <el-aside width="220px" class="sidebar">
      <div class="logo">
        <h2>研究生管理系统</h2>
      </div>
      <el-menu
        :default-active="activeMenu"
        router
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409EFF"
      >
        <el-menu-item index="/dashboard">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>
        <template v-if="isAdmin">
          <el-sub-menu index="admin">
            <template #title>
              <el-icon><UserFilled /></el-icon>
              <span>学生管理</span>
            </template>
            <el-menu-item index="/students">学生列表</el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="warning">
            <template #title>
              <el-icon><WarningFilled /></el-icon>
              <span>预警管理</span>
            </template>
            <el-menu-item index="/warning-items">预警设置</el-menu-item>
            <el-menu-item index="/warning-content-settings">内容设置</el-menu-item>
            <el-menu-item index="/warning-records">预警反馈</el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="progress">
            <template #title>
              <el-icon><Tickets /></el-icon>
              <span>进度管理</span>
            </template>
            <el-menu-item index="/progress-processes">流程管理</el-menu-item>
          </el-sub-menu>
        </template>
        <template v-else>
          <el-menu-item index="/student/warnings">
            <el-icon><BellFilled /></el-icon>
            <span>我的预警</span>
          </el-menu-item>
          <el-menu-item index="/student/progress">
            <el-icon><List /></el-icon>
            <span>我的进度</span>
          </el-menu-item>
        </template>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="header">
        <div class="header-left">
          <span>{{ pageTitle }}</span>
        </div>
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-icon><User /></el-icon>
              {{ userStore.user?.real_name }}
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main class="main-content">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const activeMenu = computed(() => route.path)
const pageTitle = computed(() => route.meta.title || '研究生管理系统')

const isAdmin = computed(() => {
  return userStore.user?.role === 'admin' || userStore.user?.role === 'super_admin'
})

const handleCommand = (command) => {
  if (command === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.layout-container {
  height: 100%;
}

.sidebar {
  background-color: #304156;
  overflow: hidden;
}

.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #2b3a4a;
}

.logo h2 {
  color: #fff;
  font-size: 16px;
  margin: 0;
}

.header {
  background-color: #fff;
  border-bottom: 1px solid #e6e6e6;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.header-left span {
  font-size: 18px;
  font-weight: 500;
  color: #303133;
}

.user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #606266;
  gap: 5px;
}

.main-content {
  background-color: #f0f2f5;
  padding: 20px;
}
</style>
