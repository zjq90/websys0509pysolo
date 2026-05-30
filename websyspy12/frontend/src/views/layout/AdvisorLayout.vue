<template>
  <div class="layout-container">
    <div class="layout-header">
      <div style="display: flex; align-items: center; gap: 16px;">
        <span class="logo">博士后招录管理系统</span>
        <el-tag type="success">导师端</el-tag>
      </div>
      <div class="header-right">
        <el-link :underline="false" @click="$router.push('/portal')" style="margin-right: 16px; color: #606266;">
          <el-icon><View /></el-icon> 招录门户
        </el-link>
        <el-popover placement="bottom" width="400" trigger="click">
          <template #reference>
            <div style="cursor: pointer; display: flex; align-items: center; gap: 8px;">
              <el-badge :value="userStore.unreadCount" :hidden="userStore.unreadCount === 0" class="item">
                <el-icon :size="20"><Bell /></el-icon>
              </el-badge>
            </div>
          </template>
          <div style="max-height: 400px; overflow-y: auto;">
            <div v-if="notifications.length === 0" style="text-align: center; padding: 20px; color: #909399;">
              暂无通知
            </div>
            <div v-for="item in notifications" :key="item.id"
                 style="padding: 12px; border-bottom: 1px solid #e4e7ed; cursor: pointer;">
              <div style="font-weight: 600; margin-bottom: 4px;">{{ item.title }}</div>
              <div style="font-size: 12px; color: #606266;">{{ item.content }}</div>
              <div style="font-size: 12px; color: #909399; margin-top: 4px;">{{ formatTime(item.created_at) }}</div>
            </div>
          </div>
          <template #footer>
            <div style="text-align: right;">
              <el-button size="small" @click="markAllRead">全部已读</el-button>
            </div>
          </template>
        </el-popover>
        <el-dropdown @command="handleCommand">
          <div class="user-info">
            <el-avatar :size="32" style="background: #67c23a;">
              {{ userStore.userName?.charAt(0) }}
            </el-avatar>
            <span>{{ userStore.userName }}</span>
            <el-tag size="small" type="success" style="margin-left: 4px;">{{ userStore.roleLabel }}</el-tag>
            <el-icon><CaretBottom /></el-icon>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="profile">个人信息</el-dropdown-item>
              <el-dropdown-item v-if="userStore.realRole === 'admin'" command="switch_admin" divided>
                <el-icon><Switch /></el-icon> 切换到管理员端
              </el-dropdown-item>
              <el-dropdown-item v-if="userStore.realRole === 'admin'" command="switch_student">
                <el-icon><Switch /></el-icon> 切换到学生端
              </el-dropdown-item>
              <el-dropdown-item command="logout" divided>退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>
    </div>
    <div class="layout-main">
      <div class="layout-sidebar">
        <el-menu :default-active="activeMenu" router background-color="#fff" text-color="#303133" active-text-color="#67c23a">
          <el-menu-item index="/advisor/dashboard">
            <el-icon><DataAnalysis /></el-icon>
            <span>控制台</span>
          </el-menu-item>
          <el-menu-item index="/advisor/profile">
            <el-icon><User /></el-icon>
            <span>个人资料</span>
          </el-menu-item>
          <el-menu-item index="/advisor/qualifications">
            <el-icon><Postcard /></el-icon>
            <span>导师资格申请</span>
          </el-menu-item>
          <el-menu-item index="/advisor/recruitments">
            <el-icon><Document /></el-icon>
            <span>招录申请</span>
          </el-menu-item>
          <el-menu-item index="/advisor/applicants">
            <el-icon><Tickets /></el-icon>
            <span>我的申请人</span>
          </el-menu-item>
        </el-menu>
      </div>
      <div class="layout-content">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '@/store'
import { commonApi } from '@/api'
import dayjs from 'dayjs'
import {
  Bell, CaretBottom, DataAnalysis, User,
  Postcard, Document, Tickets, View, Switch
} from '@element-plus/icons-vue'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const notifications = ref([])
const activeMenu = computed(() => route.path)

onMounted(() => {
  fetchNotifications()
})

async function fetchNotifications() {
  try {
    notifications.value = await commonApi.getNotifications({ limit: 10 })
  } catch (error) {
    console.error('获取通知失败:', error)
  }
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}

async function markAllRead() {
  await userStore.markAllRead()
  notifications.value = notifications.value.map(n => ({ ...n, is_read: true }))
  ElMessage.success('已全部标记为已读')
}

async function handleCommand(command) {
  if (command === 'logout') {
    await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    userStore.logout()
    router.push('/login')
  } else if (command === 'profile') {
    router.push('/advisor/profile')
  } else if (command === 'switch_admin') {
    userStore.switchRole('admin')
    router.push('/admin/dashboard')
    ElMessage.success('已切换到管理员端')
  } else if (command === 'switch_student') {
    userStore.switchRole('student')
    router.push('/student/dashboard')
    ElMessage.success('已切换到学生端')
  }
}
</script>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.3s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
