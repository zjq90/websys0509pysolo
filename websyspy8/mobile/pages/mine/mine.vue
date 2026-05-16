<template>
  <view class="mine-container">
    <view class="header">
      <view class="avatar">
        <text class="avatar-icon">👤</text>
      </view>
      <view class="user-info">
        <text class="username">{{ user.name }}</text>
        <text class="user-id">学号：{{ user.studentId }}</text>
        <view class="user-tag">
          <text>{{ user.major }}</text>
        </view>
      </view>
    </view>

    <view class="stats-section">
      <view class="stat-item">
        <text class="stat-value">{{ stats.unreadWarnings }}</text>
        <text class="stat-label">待读预警</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.processingTasks }}</text>
        <text class="stat-label">进行中任务</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.completedTasks }}</text>
        <text class="stat-label">已完成任务</text>
      </view>
    </view>

    <view class="menu-section">
      <view class="menu-title">我的功能</view>
      
      <view class="menu-list">
        <view class="menu-item" @click="goToPage('profile')">
          <view class="menu-icon">📝</view>
          <text class="menu-text">个人信息</text>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('warnings')">
          <view class="menu-icon">⚠️</view>
          <text class="menu-text">我的预警</text>
          <view class="badge" v-if="stats.unreadWarnings > 0">{{ stats.unreadWarnings }}</view>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('progress')">
          <view class="menu-icon">📊</view>
          <text class="menu-text">我的进度</text>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('thesis')">
          <view class="menu-icon">📄</view>
          <text class="menu-text">论文管理</text>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('courses')">
          <view class="menu-icon">📚</view>
          <text class="menu-text">课程成绩</text>
          <view class="menu-arrow">›</view>
        </view>
      </view>
    </view>

    <view class="menu-section">
      <view class="menu-title">系统设置</view>
      
      <view class="menu-list">
        <view class="menu-item" @click="goToPage('settings')">
          <view class="menu-icon">⚙️</view>
          <text class="menu-text">通知设置</text>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('help')">
          <view class="menu-icon">❓</view>
          <text class="menu-text">帮助中心</text>
          <view class="menu-arrow">›</view>
        </view>
        
        <view class="menu-item" @click="goToPage('about')">
          <view class="menu-icon">ℹ️</view>
          <text class="menu-text">关于我们</text>
          <view class="menu-arrow">›</view>
        </view>
      </view>
    </view>

    <view class="logout-section">
      <button class="logout-btn" @click="handleLogout">退出登录</button>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const user = ref({
  name: '张三',
  studentId: '2023001',
  major: '计算机科学与技术',
  department: '计算机学院',
  grade: '2023级',
  educationType: '硕士',
  tutor: '王教授'
})

const stats = ref({
  unreadWarnings: 2,
  processingTasks: 3,
  completedTasks: 8
})

const goToPage = (page) => {
  if (page === 'warnings') {
    uni.switchTab({
      url: '/pages/warnings/warnings'
    })
  } else if (page === 'progress') {
    uni.switchTab({
      url: '/pages/progress/progress'
    })
  } else {
    uni.showToast({
      title: `进入${page}页面`,
      icon: 'none'
    })
  }
}

const handleLogout = () => {
  uni.showModal({
    title: '提示',
    content: '确定要退出登录吗？',
    success: (res) => {
      if (res.confirm) {
        uni.removeStorageSync('token')
        uni.removeStorageSync('user')
        uni.reLaunch({
          url: '/pages/login/login'
        })
      }
    }
  })
}
</script>

<style scoped>
.mine-container {
  min-height: 100vh;
  background: #f5f5f5;
  padding-bottom: 40rpx;
}

.header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 80rpx 40rpx 60rpx;
  display: flex;
  align-items: center;
  gap: 30rpx;
}

.avatar {
  width: 120rpx;
  height: 120rpx;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar-icon {
  font-size: 60rpx;
}

.user-info {
  flex: 1;
}

.username {
  display: block;
  font-size: 36rpx;
  font-weight: bold;
  color: #fff;
  margin-bottom: 10rpx;
}

.user-id {
  display: block;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 16rpx;
}

.user-tag {
  display: inline-block;
  padding: 8rpx 20rpx;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 30rpx;
}

.user-tag text {
  font-size: 22rpx;
  color: #fff;
}

.stats-section {
  display: flex;
  background: #fff;
  margin: -30rpx 30rpx 30rpx;
  border-radius: 20rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.08);
  position: relative;
  z-index: 1;
}

.stat-item {
  flex: 1;
  text-align: center;
  padding: 40rpx 0;
  border-right: 2rpx solid #f5f5f5;
}

.stat-item:last-child {
  border-right: none;
}

.stat-value {
  display: block;
  font-size: 40rpx;
  font-weight: bold;
  color: #667eea;
  margin-bottom: 10rpx;
}

.stat-label {
  font-size: 24rpx;
  color: #999;
}

.menu-section {
  margin-bottom: 30rpx;
}

.menu-title {
  font-size: 28rpx;
  color: #666;
  padding: 20rpx 40rpx;
}

.menu-list {
  background: #fff;
}

.menu-item {
  display: flex;
  align-items: center;
  padding: 30rpx 40rpx;
  border-bottom: 2rpx solid #f5f5f5;
  position: relative;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-icon {
  font-size: 40rpx;
  margin-right: 24rpx;
}

.menu-text {
  flex: 1;
  font-size: 28rpx;
  color: #333;
}

.badge {
  position: absolute;
  right: 70rpx;
  top: 50%;
  transform: translateY(-50%);
  min-width: 36rpx;
  height: 36rpx;
  line-height: 36rpx;
  text-align: center;
  background: #f56c6c;
  color: #fff;
  font-size: 20rpx;
  border-radius: 18rpx;
  padding: 0 8rpx;
}

.menu-arrow {
  font-size: 32rpx;
  color: #ccc;
}

.logout-section {
  padding: 0 30rpx;
  margin-top: 40rpx;
}

.logout-btn {
  width: 100%;
  height: 88rpx;
  line-height: 88rpx;
  background: #fff;
  color: #f56c6c;
  border: none;
  border-radius: 16rpx;
  font-size: 30rpx;
}

.logout-btn:active {
  background: #fef0f0;
}
</style>
