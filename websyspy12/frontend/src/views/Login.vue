<template>
  <div class="login-container">
    <div class="login-box">
      <div class="login-title">
        <h1>博士后招录管理系统</h1>
        <p>Postdoctoral Recruitment Management System</p>
      </div>
      <el-form :model="loginForm" :rules="loginRules" ref="loginFormRef" @keyup.enter="handleLogin">
        <el-form-item prop="username">
          <el-input v-model="loginForm.username" placeholder="请输入用户名" size="large" :prefix-icon="User" />
        </el-form-item>
        <el-form-item prop="password">
          <el-input v-model="loginForm.password" type="password" placeholder="请输入密码" size="large" :prefix-icon="Lock" show-password />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" size="large" style="width: 100%" :loading="loading" @click="handleLogin">
            登 录
          </el-button>
        </el-form-item>
      </el-form>
      <div style="text-align: center; margin-top: 15px;">
        <el-link type="primary" @click="goToPortal">
          <el-icon><View /></el-icon>
          访问招录门户（无需登录）
        </el-link>
      </div>
      <div style="margin-top: 20px; padding: 12px; background: #f5f7fa; border-radius: 4px; font-size: 12px; color: #909399;">
        <div style="font-weight: bold; margin-bottom: 6px; color: #606266;">测试账号：</div>
        <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px;">
          <div class="test-account" @click="fillAccount('admin', 'admin123')">
            <el-tag type="primary" size="small">管理员</el-tag>
            <div>admin / admin123</div>
          </div>
          <div class="test-account" @click="fillAccount('advisor1', 'advisor123')">
            <el-tag type="success" size="small">导师</el-tag>
            <div>advisor1 / advisor123</div>
          </div>
          <div class="test-account" @click="fillAccount('student1', 'student123')">
            <el-tag type="warning" size="small">学生</el-tag>
            <div>student1 / student123</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { User, Lock, View } from '@element-plus/icons-vue'
import { useUserStore } from '@/store'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()

const loginFormRef = ref(null)
const loading = ref(false)

const loginForm = reactive({
  username: '',
  password: ''
})

const loginRules = {
  username: [{ required: true, message: '请输入用户名', trigger: 'blur' }],
  password: [{ required: true, message: '请输入密码', trigger: 'blur' }]
}

function fillAccount(username, password) {
  loginForm.username = username
  loginForm.password = password
}

function getRoleDashboard(role) {
  const dashboards = {
    admin: '/admin/dashboard',
    advisor: '/advisor/dashboard',
    student: '/student/dashboard'
  }
  return dashboards[role] || '/portal'
}

async function handleLogin() {
  if (!loginFormRef.value) return
  await loginFormRef.value.validate(async (valid) => {
    if (valid) {
      loading.value = true
      try {
        const response = await userStore.login(loginForm.username, loginForm.password)
        const role = response.user.role
        ElMessage.success(`登录成功，欢迎${role === 'admin' ? '管理员' : role === 'advisor' ? '导师' : '同学'}！`)
        const redirect = route.query.redirect || getRoleDashboard(role)
        router.push(redirect)
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '登录失败，请检查用户名和密码')
      } finally {
        loading.value = false
      }
    }
  })
}

function goToPortal() {
  router.push('/portal')
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-box {
  width: 460px;
  padding: 40px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.2);
}

.login-title {
  text-align: center;
  margin-bottom: 30px;
}

.login-title h1 {
  font-size: 24px;
  color: #303133;
  margin: 0 0 8px 0;
}

.login-title p {
  font-size: 13px;
  color: #909399;
  margin: 0;
}

.test-account {
  text-align: center;
  padding: 8px 4px;
  border-radius: 4px;
  cursor: pointer;
  transition: background 0.2s;
}

.test-account:hover {
  background: #e8eaed;
}

.test-account div {
  margin-top: 4px;
  font-size: 11px;
}
</style>
