<template>
  <view class="container">
    <view class="profile-header">
      <view class="avatar">
        <text class="avatar-icon">👤</text>
      </view>
      <view class="user-info">
        <text class="username">{{ userInfo?.username || '用户' }}</text>
        <text class="role">{{ getRoleName(userInfo?.role) }}</text>
      </view>
    </view>

    <view class="card">
      <view class="section-title">基本信息</view>
      <view class="info-list">
        <view class="info-item">
          <text class="info-label">学号</text>
          <text class="info-value">2021001001</text>
        </view>
        <view class="info-item">
          <text class="info-label">姓名</text>
          <text class="info-value">张三</text>
        </view>
        <view class="info-item">
          <text class="info-label">学院</text>
          <text class="info-value">计算机学院</text>
        </view>
        <view class="info-item">
          <text class="info-label">专业</text>
          <text class="info-value">计算机科学与技术</text>
        </view>
        <view class="info-item">
          <text class="info-label">年级</text>
          <text class="info-value">2021级</text>
        </view>
        <view class="info-item">
          <text class="info-label">导师</text>
          <text class="info-value">李教授</text>
        </view>
      </view>
    </view>

    <view class="card">
      <view class="section-title">统计信息</view>
      <view class="stats-grid">
        <view class="stat-item">
          <text class="stat-value">2</text>
          <text class="stat-label">论文数</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">3</text>
          <text class="stat-label">科研成果</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">1</text>
          <text class="stat-label">查重次数</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">2.5年</text>
          <text class="stat-label">在读时长</text>
        </view>
      </view>
    </view>

    <view class="card">
      <view class="menu-list">
        <view class="menu-item" @click="goToEdit">
          <text class="menu-icon">✏️</text>
          <text class="menu-text">编辑资料</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="changePassword">
          <text class="menu-icon">🔐</text>
          <text class="menu-text">修改密码</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="viewNotifications">
          <text class="menu-icon">🔔</text>
          <text class="menu-text">消息通知</text>
          <text class="menu-arrow">›</text>
        </view>
        <view class="menu-item" @click="aboutApp">
          <text class="menu-icon">ℹ️</text>
          <text class="menu-text">关于系统</text>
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
import { computed } from 'vue'
import { useUserStore } from '../../stores/user'

const userStore = useUserStore()
const userInfo = computed(() => userStore.userInfo)

const getRoleName = (role) => {
  const roleMap = {
    admin: '系统管理员',
    college_admin: '学院管理员',
    student: '学生'
  }
  return roleMap[role] || '用户'
}

const goToEdit = () => {
  uni.showToast({ title: '编辑资料', icon: 'none' })
}

const changePassword = () => {
  uni.showToast({ title: '修改密码', icon: 'none' })
}

const viewNotifications = () => {
  uni.showToast({ title: '消息通知', icon: 'none' })
}

const aboutApp = () => {
  uni.showModal({
    title: '关于系统',
    content: '研究生学位管理系统 v1.0.0\n\n技术支持：UniApp + Vue3',
    showCancel: false
  })
}

const handleLogout = () => {
  uni.showModal({
    title: '提示',
    content: '确定要退出登录吗？',
    success: (res) => {
      if (res.confirm) {
        userStore.logout()
      }
    }
  })
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
  padding-bottom: 120rpx;
}

.profile-header {
  display: flex;
  align-items: center;
  padding: 40rpx 30rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 24rpx;
  margin-bottom: 20rpx;
  
  .avatar {
    width: 120rpx;
    height: 120rpx;
    background-color: rgba(255, 255, 255, 0.2);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 30rpx;
    
    .avatar-icon {
      font-size: 60rpx;
    }
  }
  
  .user-info {
    flex: 1;
    
    .username {
      font-size: 36rpx;
      font-weight: 700;
      color: #fff;
      display: block;
      margin-bottom: 10rpx;
    }
    
    .role {
      font-size: 26rpx;
      color: rgba(255, 255, 255, 0.8);
      background-color: rgba(255, 255, 255, 0.15);
      padding: 6rpx 20rpx;
      border-radius: 20rpx;
      display: inline-block;
    }
  }
}

.info-list {
  .info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 24rpx 0;
    border-bottom: 1rpx solid #f0f0f0;
    
    &:last-child {
      border-bottom: none;
    }
    
    .info-label {
      font-size: 28rpx;
      color: #606266;
    }
    
    .info-value {
      font-size: 28rpx;
      color: #303133;
      font-weight: 500;
    }
  }
}

.stats-grid {
  display: flex;
  flex-wrap: wrap;
  
  .stat-item {
    width: 50%;
    text-align: center;
    padding: 30rpx 0;
    
    &:nth-child(odd) {
      border-right: 1rpx solid #f0f0f0;
    }
    
    &:nth-child(-n+2) {
      border-bottom: 1rpx solid #f0f0f0;
    }
    
    .stat-value {
      font-size: 40rpx;
      font-weight: 700;
      color: #409eff;
      display: block;
      margin-bottom: 10rpx;
    }
    
    .stat-label {
      font-size: 24rpx;
      color: #909399;
    }
  }
}

.menu-list {
  .menu-item {
    display: flex;
    align-items: center;
    padding: 30rpx 0;
    border-bottom: 1rpx solid #f0f0f0;
    
    &:last-child {
      border-bottom: none;
    }
    
    .menu-icon {
      font-size: 36rpx;
      margin-right: 20rpx;
    }
    
    .menu-text {
      flex: 1;
      font-size: 28rpx;
      color: #303133;
    }
    
    .menu-arrow {
      font-size: 32rpx;
      color: #c0c4cc;
    }
  }
}

.logout-btn {
  width: 100%;
  height: 88rpx;
  background-color: #fff;
  color: #f56c6c;
  border: none;
  border-radius: 44rpx;
  font-size: 32rpx;
  margin-top: 20rpx;
}
</style>
