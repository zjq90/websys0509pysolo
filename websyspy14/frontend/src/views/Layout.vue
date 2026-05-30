<template>
  <el-container class="layout-container">
    <el-aside width="240px" class="layout-aside">
      <div class="logo-section">
        <el-icon size="24" color="#fff"><School /></el-icon>
        <span>博士后在站管理</span>
      </div>
      <el-menu :default-active="activeMenu" router background-color="#1d1e3a" text-color="#b0b3c7" active-text-color="#409eff">
        <el-menu-item index="/topic-proposal">
          <el-icon><Document /></el-icon>
          <span>开题管理</span>
        </el-menu-item>
        <el-menu-item index="/academic-seminar">
          <el-icon><Microphone /></el-icon>
          <span>学术报告会</span>
        </el-menu-item>
        <el-menu-item index="/mid-term-report">
          <el-icon><DataAnalysis /></el-icon>
          <span>中期汇报</span>
        </el-menu-item>
        <el-menu-item index="/academic-exchange">
          <el-icon><Promotion /></el-icon>
          <span>学术交流项目</span>
        </el-menu-item>
        <el-menu-item index="/departure-assessment">
          <el-icon><Checked /></el-icon>
          <span>出站考核</span>
        </el-menu-item>
        <el-menu-item index="/departure-material">
          <el-icon><FolderOpened /></el-icon>
          <span>出站资料</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="layout-header">
        <div class="header-left">
          <span class="page-title">{{ currentTitle }}</span>
        </div>
        <div class="header-right">
          <el-tag :type="userRole === 'admin' ? 'danger' : 'primary'" effect="dark" size="small">
            {{ userRole === 'admin' ? '管理员' : '博士后' }}
          </el-tag>
          <span class="user-name">{{ userName }}</span>
          <el-button type="danger" text size="small" @click="handleLogout">
            <el-icon><SwitchButton /></el-icon> 退出
          </el-button>
        </div>
      </el-header>
      <el-main class="layout-main">
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const user = JSON.parse(localStorage.getItem('user') || '{}')
const userName = computed(() => user.name || '')
const userRole = computed(() => user.role || '')
const activeMenu = computed(() => route.path)
const currentTitle = computed(() => route.meta?.title || '')

const handleLogout = () => {
  localStorage.removeItem('user')
  router.push('/login')
}
</script>

<style scoped>
.layout-container {
  height: 100vh;
}
.layout-aside {
  background: #1d1e3a;
  overflow-y: auto;
}
.logo-section {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  color: #fff;
  font-size: 16px;
  font-weight: 600;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}
.layout-header {
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 1px 4px rgba(0,0,0,0.08);
  padding: 0 24px;
  z-index: 10;
}
.header-left .page-title {
  font-size: 18px;
  font-weight: 600;
  color: #303133;
}
.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}
.user-name {
  font-size: 14px;
  color: #606266;
}
.layout-main {
  background: #f5f7fa;
  padding: 20px;
  overflow-y: auto;
}
.el-menu {
  border-right: none !important;
}
.el-menu-item {
  height: 50px;
  line-height: 50px;
}
.el-menu-item:hover {
  background-color: rgba(64,158,255,0.15) !important;
}
.el-menu-item.is-active {
  background-color: rgba(64,158,255,0.2) !important;
  border-right: 3px solid #409eff;
}
</style>
