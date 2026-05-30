<template>
  <div style="min-height: 100vh; display: flex; align-items: center; justify-content: center; flex-direction: column; background: #f5f7fa;">
    <h1 style="font-size: 100px; color: #409eff; margin: 0;">404</h1>
    <p style="font-size: 20px; color: #606266; margin: 20px 0;">页面不存在</p>
    <div style="display: flex; gap: 12px;">
      <el-button type="primary" @click="goHome">回到首页</el-button>
      <el-button @click="goBack">返回上页</el-button>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useUserStore } from '@/store'

const router = useRouter()
const userStore = useUserStore()

function goHome() {
  if (userStore.isLoggedIn) {
    router.push(userStore.getDashboardPath(userStore.userRole))
  } else {
    router.push('/portal')
  }
}

function goBack() {
  router.back()
}
</script>
