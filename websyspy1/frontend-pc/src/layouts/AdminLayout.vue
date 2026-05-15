<template>
  <div class="admin-layout">
    <el-container>
      <el-aside width="250px" class="sidebar">
        <div class="logo">
          <h2>研究生管理系统</h2>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="menu"
          router
          background-color="#304156"
          text-color="#bfcbd9"
          active-text-color="#409EFF"
        >
          <el-menu-item index="/admin/dashboard">
            <el-icon><Odometer /></el-icon>
            <span>管理首页</span>
          </el-menu-item>
          <el-menu-item index="/admin/users">
            <el-icon><User /></el-icon>
            <span>用户管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/departments">
            <el-icon><OfficeBuilding /></el-icon>
            <span>院系管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/majors">
            <el-icon><Reading /></el-icon>
            <span>专业管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/tutors">
            <el-icon><Avatar /></el-icon>
            <span>导师管理</span>
          </el-menu-item>
          <el-sub-menu index="admission">
            <template #title>
              <el-icon><Document /></el-icon>
              <span>招生管理</span>
            </template>
            <el-menu-item index="/admin/admission-plans">招生计划</el-menu-item>
            <el-menu-item index="/admin/applications">报名审核</el-menu-item>
            <el-menu-item index="/admin/exam-scores">成绩管理</el-menu-item>
          </el-sub-menu>
          <el-sub-menu index="enrollment">
            <template #title>
              <el-icon><Trophy /></el-icon>
              <span>录取管理</span>
            </template>
            <el-menu-item index="/admin/adjustments">调剂管理</el-menu-item>
            <el-menu-item index="/admin/enrollments">录取确认</el-menu-item>
          </el-sub-menu>
          <el-menu-item index="/admin/notices">
            <el-icon><Bell /></el-icon>
            <span>通知管理</span>
          </el-menu-item>
          <el-menu-item index="/admin/faqs">
            <el-icon><ChatDotRound /></el-icon>
            <span>问答管理</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-container>
        <el-header class="header">
          <div class="header-left">
            <el-breadcrumb separator="/">
              <el-breadcrumb-item :to="{ path: '/admin/dashboard' }">首页</el-breadcrumb-item>
              <el-breadcrumb-item>{{ pageTitle }}</el-breadcrumb-item>
            </el-breadcrumb>
          </div>
          <div class="header-right">
            <el-dropdown @command="handleCommand">
              <span class="user-info">
                <el-icon><User /></el-icon>
                {{ userStore.user.real_name || userStore.user.username }}
                <el-icon class="el-icon--right"><ArrowDown /></el-icon>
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
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useUserStore } from '@/store/user'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const activeMenu = computed(() => route.path)
const pageTitle = computed(() => route.meta.title || '')

const handleCommand = (command) => {
  if (command === 'logout') {
    userStore.logout()
    router.push('/login')
  }
}
</script>

<style scoped>
.admin-layout {
  height: 100vh;
}

.sidebar {
  background: #304156;
  overflow-x: hidden;
}

.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  background: #2b2f3a;
  color: white;
}

.logo h2 {
  font-size: 18px;
  margin: 0;
}

.menu {
  border-right: none;
}

.header {
  background: white;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  border-bottom: 1px solid #e6e6e6;
}

.header-right .user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #333;
}

.header-right .user-info .el-icon {
  margin: 0 5px;
}

.main-content {
  background: #f0f2f5;
  overflow-y: auto;
}
</style>
