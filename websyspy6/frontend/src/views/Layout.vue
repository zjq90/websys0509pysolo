<template>
  <el-container class="layout-container">
    <el-aside width="240px" class="sidebar">
      <div class="logo">
        <h3>研究生管理系统</h3>
      </div>
      <el-menu
        :default-active="activeMenu"
        class="menu"
        router
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
      >
        <el-menu-item index="/dashboard">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>
        
        <el-sub-menu index="scholarship-group">
          <template #title>
            <el-icon><Medal /></el-icon>
            <span>奖助管理</span>
          </template>
          <el-menu-item index="/scholarship">奖学金申请</el-menu-item>
          <el-menu-item index="/stipend">助学金申请</el-menu-item>
        </el-sub-menu>

        <el-menu-item index="/assistant">
          <el-icon><User /></el-icon>
          <span>助理岗位</span>
        </el-menu-item>

        <el-menu-item index="/political">
          <el-icon><StarFilled /></el-icon>
          <span>政治面貌</span>
        </el-menu-item>

        <el-menu-item index="/loan">
          <el-icon><Money /></el-icon>
          <span>助学贷款</span>
        </el-menu-item>

        <el-menu-item index="/leave">
          <el-icon><Calendar /></el-icon>
          <span>请假申请</span>
        </el-menu-item>

        <el-sub-menu index="admin-group" v-if="isAdmin">
          <template #title>
            <el-icon><Setting /></el-icon>
            <span>管理审核</span>
          </template>
          <el-menu-item index="/admin/scholarship-applications">奖助审核</el-menu-item>
          <el-menu-item index="/admin/assistant-applications">助理审核</el-menu-item>
          <el-menu-item index="/admin/loan-applications">贷款审核</el-menu-item>
          <el-menu-item index="/admin/leave-applications">请假审核</el-menu-item>
        </el-sub-menu>
      </el-menu>
    </el-aside>

    <el-container class="main-container">
      <el-header class="header">
        <div class="header-left">
          <el-breadcrumb separator="/">
            <el-breadcrumb-item :to="{ path: '/' }">首页</el-breadcrumb-item>
            <el-breadcrumb-item>{{ currentPage }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-icon><UserFilled /></el-icon>
              {{ username }}
              <el-icon class="el-icon--right"><arrow-down /></el-icon>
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
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/store/user'

const router = useRouter()
const route = useRoute()
const { state, logout } = useUserStore()

const username = computed(() => state.username)
const isAdmin = computed(() => state.role === 'admin')

const activeMenu = computed(() => route.path)

const currentPage = computed(() => {
  const path = route.path
  const pageMap = {
    '/dashboard': '首页',
    '/scholarship': '奖学金申请',
    '/stipend': '助学金申请',
    '/assistant': '助理岗位',
    '/political': '政治面貌',
    '/loan': '助学贷款',
    '/leave': '请假申请',
    '/admin/scholarship-applications': '奖助审核',
    '/admin/assistant-applications': '助理审核',
    '/admin/loan-applications': '贷款审核',
    '/admin/leave-applications': '请假审核'
  }
  return pageMap[path] || '未知页面'
})

const handleCommand = (command) => {
  if (command === 'logout') {
    logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.layout-container {
  height: 100vh;
}

.sidebar {
  background-color: #304156;
  overflow: hidden;
}

.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  background: #263445;
}

.logo h3 {
  color: white;
  font-size: 18px;
  margin: 0;
}

.menu {
  border: none;
  height: calc(100% - 60px);
  overflow-y: auto;
}

.main-container {
  display: flex;
  flex-direction: column;
}

.header {
  background: white;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
}

.header-right .user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #606266;
}

.main-content {
  background: #f5f7fa;
  padding: 20px;
  overflow-y: auto;
}
</style>
