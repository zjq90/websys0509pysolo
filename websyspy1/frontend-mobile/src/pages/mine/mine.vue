<template>
  <view class="container">
    <view class="user-card">
      <view class="avatar-box">
        <text class="avatar-text">{{ userInfo.name.charAt(0) }}</text>
      </view>
      <view class="user-info">
        <text class="user-name">{{ userInfo.name }}</text>
        <text class="user-id">学号：{{ userInfo.studentId }}</text>
        <text class="user-major">报考专业：{{ userInfo.major }}</text>
      </view>
    </view>

    <view class="status-card">
      <view class="status-item" v-for="item in statusList" :key="item.label">
        <text class="status-label">{{ item.label }}</text>
        <text class="status-value" :class="item.color">{{ item.value }}</text>
      </view>
    </view>

    <view class="menu-list">
      <view class="menu-group">
        <view class="menu-item" @click="navTo('/pages/application/application')">
          <text class="menu-icon">📝</text>
          <text class="menu-text">报名信息</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/score/score')">
          <text class="menu-icon">📊</text>
          <text class="menu-text">成绩查询</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>

      <view class="menu-group">
        <view class="menu-item" @click="navTo('/pages/notice/notice')">
          <text class="menu-icon">📢</text>
          <text class="menu-text">通知公告</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/faq/faq')">
          <text class="menu-icon">💬</text>
          <text class="menu-text">在线问答</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>

      <view class="menu-group">
        <view class="menu-item" @click="showProfile">
          <text class="menu-icon">👤</text>
          <text class="menu-text">个人信息</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="showSettings">
          <text class="menu-icon">⚙️</text>
          <text class="menu-text">设置</text>
          <text class="menu-arrow">›</text>
        </view>
      </view>
    </view>

    <button class="logout-btn" @click="handleLogout">
      退出登录
    </button>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const userInfo = ref({
  name: '未登录',
  studentId: '-',
  major: '-'
})

const statusList = ref([
  { label: '报名状态', value: '未报名', color: 'info' },
  { label: '审核状态', value: '待审核', color: 'info' },
  { label: '录取状态', value: '待录取', color: 'warning' }
])

const navTo = (url) => {
  const token = uni.getStorageSync('token')
  if (!token) {
    uni.showToast({
      title: '请先登录',
      icon: 'none'
    })
    setTimeout(() => {
      uni.navigateTo({ url: '/pages/login/login' })
    }, 1500)
    return
  }
  uni.navigateTo({ url })
}

const showProfile = () => {
  const token = uni.getStorageSync('token')
  if (!token) {
    uni.showToast({
      title: '请先登录',
      icon: 'none'
    })
    return
  }
  const storedUser = uni.getStorageSync('userInfo')
  const user = storedUser ? JSON.parse(storedUser) : userInfo.value
  uni.showModal({
    title: '个人信息',
    content: `姓名：${user.real_name || user.name}\n用户名：${user.username}\n邮箱：${user.email || '-'}`,
    showCancel: false
  })
}

const showSettings = () => {
  uni.showToast({
    title: '设置功能开发中',
    icon: 'none'
  })
}

const handleLogout = () => {
  uni.showModal({
    title: '提示',
    content: '确定要退出登录吗？',
    success: (res) => {
      if (res.confirm) {
        uni.removeStorageSync('token')
        uni.removeStorageSync('userInfo')
        uni.showToast({
          title: '已退出登录',
          icon: 'success'
        })
        setTimeout(() => {
          uni.reLaunch({ url: '/pages/login/login' })
        }, 1000)
      }
    }
  })
}

onMounted(() => {
  const storedUser = uni.getStorageSync('userInfo')
  if (storedUser) {
    const user = JSON.parse(storedUser)
    userInfo.value = {
      name: user.real_name || user.username,
      studentId: user.id || '-',
      major: '-'
    }
  }
})
</script>

<style scoped>
.container {
  padding: 20rpx;
  padding-bottom: 60rpx;
  min-height: 100vh;
  background: #f5f5f5;
}

.user-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 24rpx;
  padding: 50rpx 40rpx;
  display: flex;
  align-items: center;
  margin-bottom: 30rpx;
}

.avatar-box {
  width: 120rpx;
  height: 120rpx;
  background: rgba(255,255,255,0.3);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.avatar-text {
  font-size: 48rpx;
  font-weight: bold;
  color: white;
}

.user-info {
  margin-left: 30rpx;
  flex: 1;
}

.user-name {
  display: block;
  font-size: 36rpx;
  font-weight: bold;
  color: white;
  margin-bottom: 12rpx;
}

.user-id, .user-major {
  display: block;
  font-size: 26rpx;
  color: rgba(255,255,255,0.9);
  margin-bottom: 8rpx;
}

.status-card {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
  display: flex;
  justify-content: space-around;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.status-item {
  text-align: center;
}

.status-label {
  display: block;
  font-size: 24rpx;
  color: #999;
  margin-bottom: 12rpx;
}

.status-value {
  display: block;
  font-size: 28rpx;
  font-weight: 500;
}

.status-value.success {
  color: #67c23a;
}

.status-value.warning {
  color: #e6a23c;
}

.status-value.info {
  color: #909399;
}

.menu-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
  margin-bottom: 40rpx;
}

.menu-group {
  background: white;
  border-radius: 16rpx;
  overflow: hidden;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.menu-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-icon {
  font-size: 40rpx;
  margin-right: 20rpx;
}

.menu-text {
  flex: 1;
  font-size: 28rpx;
  color: #333;
}

.menu-arrow {
  font-size: 32rpx;
  color: #ccc;
}

.logout-btn {
  width: 100%;
  height: 88rpx;
  background: white;
  color: #f56c6c;
  border: none;
  border-radius: 16rpx;
  font-size: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}
</style>
