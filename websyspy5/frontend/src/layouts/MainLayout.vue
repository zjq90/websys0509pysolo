<template>
  <el-container class="layout-container">
    <el-aside width="240px" class="sidebar">
      <div class="logo">
        <span>研究生学位管理系统</span>
      </div>
      <el-menu :default-active="activeMenu" router background-color="#304156" text-color="#bfcbd9" active-text-color="#409eff">
        <el-menu-item index="/">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>
        <el-sub-menu index="student">
          <template #title>
            <el-icon><User /></el-icon>
            <span>学生中心</span>
          </template>
          <el-menu-item index="/student/thesis">论文管理</el-menu-item>
          <el-menu-item index="/student/plagiarism">查重管理</el-menu-item>
          <el-menu-item index="/student/achievements">科研成果</el-menu-item>
          <el-menu-item index="/student/degree">学位申请</el-menu-item>
          <el-menu-item index="/student/profile">个人信息</el-menu-item>
        </el-sub-menu>
        <el-sub-menu index="admin">
          <template #title>
            <el-icon><Setting /></el-icon>
            <span>管理中心</span>
          </template>
          <el-menu-item index="/admin/students">学生管理</el-menu-item>
          <el-menu-item index="/admin/colleges">学院管理</el-menu-item>
          <el-menu-item index="/admin/thesis-review">论文审核</el-menu-item>
          <el-menu-item index="/admin/degree-review">学位审核</el-menu-item>
          <el-menu-item index="/admin/certificates">证书管理</el-menu-item>
        </el-sub-menu>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header class="header">
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <span>研究生学位管理系统</span>
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-icon><User /></el-icon>
              管理员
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
</template>

<script>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { HomeFilled, User, Setting, ArrowDown } from '@element-plus/icons-vue'

export default {
  name: 'MainLayout',
  components: { HomeFilled, User, Setting, ArrowDown },
  setup() {
    const route = useRoute()
    const router = useRouter()
    const activeMenu = computed(() => route.path)
    
    const handleCommand = (command) => {
      if (command === 'logout') {
        ElMessage.success('已退出登录')
        router.push('/login')
      }
    }
    
    return {
      activeMenu,
      handleCommand
    }
  }
}
</script>

<style scoped>
.layout-container {
  height: 100vh;
}
.sidebar {
  background-color: #304156;
  overflow-x: hidden;
}
.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  color: #fff;
  font-size: 16px;
  font-weight: bold;
  border-bottom: 1px solid #1f2d3d;
}
.header {
  background-color: #fff;
  border-bottom: 1px solid #e6e6e6;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
}
.main-content {
  background-color: #f0f2f5;
  overflow-y: auto;
}
</style>
