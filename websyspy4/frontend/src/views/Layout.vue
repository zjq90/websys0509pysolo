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
        active-text-color="#409eff"
      >
        <el-menu-item index="/dashboard">
          <el-icon><HomeFilled /></el-icon>
          <span>首页</span>
        </el-menu-item>
        
        <template v-if="userRole === 'admin'">
          <el-sub-menu index="/departments">
            <template #title>
              <el-icon><OfficeBuilding /></el-icon>
              <span>院系管理</span>
            </template>
            <el-menu-item index="/departments">院系列表</el-menu-item>
          </el-sub-menu>
        </template>
        
        <el-sub-menu index="/supervisors">
          <template #title>
            <el-icon><UserFilled /></el-icon>
            <span>导师管理</span>
          </template>
          <el-menu-item index="/supervisors">导师列表</el-menu-item>
          <el-menu-item index="/supervisors/showcase">导师风采</el-menu-item>
        </el-sub-menu>
        
        <template v-if="userRole === 'admin' || userRole === 'supervisor'">
          <el-menu-item index="/students">
            <el-icon><Avatar /></el-icon>
            <span>学生管理</span>
          </el-menu-item>
        </template>
        
        <el-sub-menu index="/selection">
          <template #title>
            <el-icon><Connection /></el-icon>
            <span>师生互选</span>
          </template>
          <el-menu-item v-if="userRole === 'admin'" index="/selection/schedules">互选计划</el-menu-item>
          <el-menu-item v-if="userRole === 'student'" index="/selection/apply">导师申请</el-menu-item>
          <el-menu-item v-if="userRole === 'admin' || userRole === 'supervisor'" index="/selection/applications">申请审核</el-menu-item>
          <el-menu-item index="/selection/supervisions">指导关系</el-menu-item>
        </el-sub-menu>
        
        <el-sub-menu index="/defenses">
          <template #title>
            <el-icon><Document /></el-icon>
            <span>答辩管理</span>
          </template>
          <el-menu-item index="/defenses">答辩列表</el-menu-item>
          <el-menu-item v-if="userRole === 'student'" index="/defenses/apply">答辩申请</el-menu-item>
        </el-sub-menu>
        
        <el-menu-item v-if="userRole === 'admin'" index="/users">
          <el-icon><Users /></el-icon>
          <span>用户管理</span>
        </el-menu-item>
        
        <el-menu-item index="/profile">
          <el-icon><Setting /></el-icon>
          <span>个人中心</span>
        </el-menu-item>
      </el-menu>
    </el-aside>
    
    <el-container class="main-container">
      <el-header class="header">
        <div class="header-left">
          <span class="page-title">{{ pageTitle }}</span>
        </div>
        <div class="header-right">
          <el-dropdown @command="handleCommand">
            <span class="user-info">
              <el-icon><User /></el-icon>
              {{ userName }}
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="profile">个人中心</el-dropdown-item>
                <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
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
import { useUserStore } from '@/stores/user'
import { ElMessageBox } from 'element-plus'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const userRole = computed(() => userStore.userRole)
const userName = computed(() => userStore.userName)
const activeMenu = computed(() => route.path)
const pageTitle = computed(() => route.meta.title || '研究生管理系统')

const handleCommand = async (command) => {
  if (command === 'profile') {
    router.push('/profile')
  } else if (command === 'logout') {
    try {
      await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      })
      userStore.logout()
      router.push('/login')
    } catch {
    }
  }
}
</script>

<style scoped lang="scss">
.layout-container {
  height: 100vh;
}

.sidebar {
  background: #304156;
  overflow-x: hidden;
  
  .logo {
    height: 60px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #283444;
    
    h2 {
      color: white;
      font-size: 16px;
      font-weight: 600;
    }
  }
}

.main-container {
  display: flex;
  flex-direction: column;
}

.header {
  background: white;
  border-bottom: 1px solid #e6e6e6;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
  
  .header-left {
    .page-title {
      font-size: 18px;
      font-weight: 600;
      color: #303133;
    }
  }
  
  .header-right {
    .user-info {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      color: #606266;
      
      &:hover {
        color: #409eff;
      }
    }
  }
}

.main-content {
  background: #f5f7fa;
  overflow-y: auto;
}
</style>
