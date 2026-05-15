<template>
  <view class="container">
    <view class="profile-header">
      <view class="avatar">
        {{ user?.real_name?.charAt(0) || '用' }}
      </view>
      <view class="user-info">
        <view class="name">{{ user?.real_name }}</view>
        <view class="username">{{ user?.username }}</view>
        <view class="role-tag">{{ getRoleText(user?.role) }}</view>
      </view>
    </view>
    
    <view class="menu-list">
      <view class="menu-item" @click="goToPage('/pages/selection/my')">
        <view class="menu-icon">📋</view>
        <view class="menu-text">我的申请</view>
        <view class="menu-arrow">›</view>
      </view>
      
      <view class="menu-item" @click="goToPage('/pages/defenses/my')">
        <view class="menu-icon">📄</view>
        <view class="menu-text">我的答辩</view>
        <view class="menu-arrow">›</view>
      </view>
      
      <view class="menu-item">
        <view class="menu-icon">📧</view>
        <view class="menu-text">邮箱</view>
        <view class="menu-value">{{ user?.email || '未设置' }}</view>
        <view class="menu-arrow">›</view>
      </view>
      
      <view class="menu-item">
        <view class="menu-icon">📱</view>
        <view class="menu-text">电话</view>
        <view class="menu-value">{{ user?.phone || '未设置' }}</view>
        <view class="menu-arrow">›</view>
      </view>
      
      <view class="menu-item">
        <view class="menu-icon">⏰</view>
        <view class="menu-text">账号状态</view>
        <view class="menu-value status-active" v-if="user?.status === 'active'">正常</view>
        <view class="menu-value status-inactive" v-else>禁用</view>
      </view>
    </view>
    
    <view class="logout-section">
      <button class="logout-btn" @click="handleLogout">退出登录</button>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      user: null
    }
  },
  onLoad() {
    this.user = uni.getStorageSync('user')
  },
  onShow() {
    this.user = uni.getStorageSync('user')
  },
  methods: {
    getRoleText(role) {
      const roleMap = {
        admin: '管理员',
        supervisor: '导师',
        student: '学生'
      }
      return roleMap[role] || role
    },
    goToPage(url) {
      uni.navigateTo({ url })
    },
    handleLogout() {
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
  }
}
</script>

<style scoped>
.container {
  padding: 0;
  background: #f5f5f5;
  min-height: 100vh;
}

.profile-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 60rpx 40rpx;
  display: flex;
  align-items: center;
  gap: 30rpx;
}

.avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
  font-size: 50rpx;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.user-info {
  flex: 1;
}

.name {
  font-size: 36rpx;
  font-weight: 600;
  color: #fff;
  margin-bottom: 8rpx;
}

.username {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.8);
  margin-bottom: 10rpx;
}

.role-tag {
  display: inline-block;
  padding: 6rpx 16rpx;
  background: rgba(255, 255, 255, 0.2);
  color: #fff;
  border-radius: 20rpx;
  font-size: 22rpx;
}

.menu-list {
  margin-top: 20rpx;
  background: #fff;
}

.menu-item {
  display: flex;
  align-items: center;
  padding: 30rpx 40rpx;
  border-bottom: 1px solid #f0f0f0;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-icon {
  font-size: 36rpx;
  margin-right: 20rpx;
}

.menu-text {
  flex: 1;
  font-size: 30rpx;
  color: #333;
}

.menu-value {
  font-size: 26rpx;
  color: #999;
  margin-right: 10rpx;
}

.status-active {
  color: #67c23a;
}

.status-inactive {
  color: #f56c6c;
}

.menu-arrow {
  font-size: 30rpx;
  color: #ccc;
}

.logout-section {
  padding: 60rpx 40rpx;
}

.logout-btn {
  width: 100%;
  height: 88rpx;
  background: #fff;
  color: #f56c6c;
  border: 1px solid #f56c6c;
  border-radius: 12rpx;
  font-size: 32rpx;
}
</style>
