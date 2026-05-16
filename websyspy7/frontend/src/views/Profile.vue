<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">个人中心</span>
    </div>
    
    <el-descriptions title="用户信息" :column="2" border>
      <el-descriptions-item label="用户名">{{ user.username }}</el-descriptions-item>
      <el-descriptions-item label="真实姓名">{{ user.real_name }}</el-descriptions-item>
      <el-descriptions-item label="邮箱">{{ user.email || '-' }}</el-descriptions-item>
      <el-descriptions-item label="电话">{{ user.phone || '-' }}</el-descriptions-item>
      <el-descriptions-item label="角色">
        <el-tag :type="user.role === 'admin' ? 'danger' : 'primary'">
          {{ user.role === 'admin' ? '管理员' : '学生' }}
        </el-tag>
      </el-descriptions-item>
      <el-descriptions-item label="注册时间">{{ formatDate(user.created_at) }}</el-descriptions-item>
    </el-descriptions>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { authAPI } from '@/api'

const user = ref({})

const loadUserInfo = async () => {
  try {
    const res = await authAPI.getUserInfo()
    user.value = res.data
  } catch (error) {
    ElMessage.error('加载用户信息失败')
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString('zh-CN')
}

onMounted(() => {
  const savedUser = JSON.parse(localStorage.getItem('user') || '{}')
  user.value = savedUser
  loadUserInfo()
})
</script>
