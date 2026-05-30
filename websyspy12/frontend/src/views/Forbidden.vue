<template>
  <div style="min-height: 100vh; display: flex; align-items: center; justify-content: center; flex-direction: column; background: #f5f7fa;">
    <h1 style="font-size: 100px; color: #e6a23c; margin: 0;">403</h1>
    <p style="font-size: 20px; color: #606266; margin: 20px 0;">您没有权限访问此页面</p>
    <p style="font-size: 14px; color: #909399; margin-bottom: 30px;">当前角色无权访问该功能，请切换角色或联系管理员</p>
    <div style="display: flex; gap: 12px;">
      <el-button type="primary" @click="goBack">返回上页</el-button>
      <el-button @click="goHome">回到首页</el-button>
      <el-button type="warning" @click="goLogin">切换账号</el-button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store'

const router = useRouter()
const userStore = useUserStore()

function goBack() {
  router.back()
}

function goHome() {
  if (userStore.isLoggedIn) {
    router.push(userStore.getDashboardPath(userStore.userRole))
  } else {
    router.push('/portal')
  }
}

function goLogin() {
  userStore.logout()
  router.push('/login')
}
</script>
