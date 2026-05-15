<template>
  <div class="student-layout">
    <el-container>
      <el-aside width="250px" class="sidebar">
        <div class="logo">
          <h2>研究生招生系统</h2>
        </div>
        <el-menu
          :default-active="activeMenu"
          class="menu"
          router
          background-color="#304156"
          text-color="#bfcbd9"
          active-text-color="#409EFF"
        >
          <el-menu-item index="/student/dashboard">
            <el-icon><Odometer /></el-icon>
            <span>首页</span>
          </el-menu-item>
          <el-menu-item index="/student/departments">
            <el-icon><OfficeBuilding /></el-icon>
            <span>院系查询</span>
          </el-menu-item>
          <el-menu-item index="/student/majors">
            <el-icon><Reading /></el-icon>
            <span>专业查询</span>
          </el-menu-item>
          <el-menu-item index="/student/tutors">
            <el-icon><Avatar /></el-icon>
            <span>导师风采</span>
          </el-menu-item>
          <el-menu-item index="/student/admission-plans">
            <el-icon><Document /></el-icon>
            <span>招生信息</span>
          </el-menu-item>
          <el-menu-item index="/student/application">
            <el-icon><Edit /></el-icon>
            <span>报名申请</span>
          </el-menu-item>
          <el-menu-item index="/student/scores">
            <el-icon><Trophy /></el-icon>
            <span>成绩查询</span>
          </el-menu-item>
          <el-menu-item index="/student/notices">
            <el-icon><Bell /></el-icon>
            <span>通知公告</span>
          </el-menu-item>
          <el-menu-item index="/student/faq">
            <el-icon><ChatDotRound /></el-icon>
            <span>在线问答</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      <el-container>
        <el-header class="header">
          <div class="header-left">
            <el-breadcrumb separator="/">
              <el-breadcrumb-item :to="{ path: '/student/dashboard' }">首页</el-breadcrumb-item>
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
.student-layout {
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
