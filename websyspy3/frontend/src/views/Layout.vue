<template>
  <el-container class="layout-container">
    <el-aside width="200px" class="sidebar">
      <div class="logo">
        <h3>研究生管理系统</h3>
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
        
        <template v-if="['admin', 'department_admin', 'teacher'].includes(user.role)">
          <el-menu-item index="/students">
            <el-icon><User /></el-icon>
            <span>学生管理</span>
          </el-menu-item>
        </template>
        
        <template v-if="user.role === 'admin'">
          <el-menu-item index="/departments">
            <el-icon><OfficeBuilding /></el-icon>
            <span>院系管理</span>
          </el-menu-item>
        </template>
        
        <template v-if="['admin', 'department_admin'].includes(user.role)">
          <el-menu-item index="/courses">
            <el-icon><Reading /></el-icon>
            <span>课程管理</span>
          </el-menu-item>
        </template>
        
        <el-menu-item index="/training-programs">
          <el-icon><Document /></el-icon>
          <span>培养方案</span>
        </el-menu-item>
        
        <template v-if="['admin', 'student'].includes(user.role)">
          <el-menu-item index="/personal-plan">
            <el-icon><Tickets /></el-icon>
            <span>个人培养计划</span>
          </el-menu-item>
        </template>
        
        <el-menu-item index="/grades">
          <el-icon><Star /></el-icon>
          <span>成绩管理</span>
        </el-menu-item>
        
        <el-menu-item index="/thesis">
          <el-icon><Files /></el-icon>
          <span>论文管理</span>
        </el-menu-item>
        
        <el-menu-item index="/joint-training">
          <el-icon><Connection /></el-icon>
          <span>联合培养</span>
        </el-menu-item>
        
        <el-menu-item index="/evaluations">
          <el-icon><ChatDotRound /></el-icon>
          <span>导师评价</span>
        </el-menu-item>
        
        <template v-if="user.role === 'student'">
          <el-menu-item index="/my-grades">
            <el-icon><Trophy /></el-icon>
            <span>我的成绩</span>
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
              {{ user.real_name }} ({{ roleText }})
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

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const user = computed(() => userStore.user)

const activeMenu = computed(() => route.path)

const pageTitle = computed(() => route.meta.title || '研究生管理系统')

const roleText = computed(() => {
  const roleMap = {
    admin: '管理员',
    student: '学生',
    teacher: '导师',
    department_admin: '院系管理员'
  }
  return roleMap[user.value.role] || user.value.role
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
  height: 100vh;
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
  color: #fff;
  background-color: #2b2f3a;
}

.logo h3 {
  margin: 0;
  font-size: 16px;
}

.header {
  background-color: #fff;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
}

.header-left {
  font-size: 18px;
  font-weight: 500;
  color: #333;
}

.user-info {
  display: flex;
  align-items: center;
  cursor: pointer;
  color: #333;
}

.user-info .el-icon {
  margin: 0 5px;
}

.main-content {
  background-color: #f0f2f5;
  padding: 20px;
  overflow-y: auto;
}
</style>
