<template>
  <view class="container">
    <view class="header">
      <view class="welcome">
        <view class="greeting">你好，{{ user?.real_name || '同学' }}</view>
        <view class="role-tag">{{ getRoleText(user?.role) }}</view>
      </view>
    </view>
    
    <view class="quick-menu">
      <view class="menu-title">快捷功能</view>
      <view class="menu-grid">
        <view class="menu-item" @click="goToPage('/pages/supervisors/list')">
          <view class="menu-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
            <text>👨‍🏫</text>
          </view>
          <view class="menu-text">导师列表</view>
        </view>
        
        <view class="menu-item" @click="goToPage('/pages/selection/apply')" v-if="user?.role === 'student'">
          <view class="menu-icon" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
            <text>📝</text>
          </view>
          <view class="menu-text">导师申请</view>
        </view>
        
        <view class="menu-item" @click="goToPage('/pages/selection/my')">
          <view class="menu-icon" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
            <text>📋</text>
          </view>
          <view class="menu-text">我的申请</view>
        </view>
        
        <view class="menu-item" @click="goToPage('/pages/defenses/apply')" v-if="user?.role === 'student'">
          <view class="menu-icon" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
            <text>🎓</text>
          </view>
          <view class="menu-text">答辩申请</view>
        </view>
        
        <view class="menu-item" @click="goToPage('/pages/defenses/my')">
          <view class="menu-icon" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);">
            <text>📄</text>
          </view>
          <view class="menu-text">我的答辩</view>
        </view>
        
        <view class="menu-item" @click="goToPage('/pages/profile/profile')">
          <view class="menu-icon" style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);">
            <text>👤</text>
          </view>
          <view class="menu-text">个人中心</view>
        </view>
      </view>
    </view>
    
    <view class="notice-section">
      <view class="section-title">系统公告</view>
      <view class="notice-list">
        <view class="notice-item">
          <view class="notice-dot"></view>
          <view class="notice-content">
            <view class="notice-title">2024年度导师遴选工作启动</view>
            <view class="notice-time">2024-01-10</view>
          </view>
        </view>
        <view class="notice-item">
          <view class="notice-dot"></view>
          <view class="notice-content">
            <view class="notice-title">研究生管理系统正式上线</view>
            <view class="notice-time">2024-01-01</view>
          </view>
        </view>
      </view>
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
      if (url.includes('/pages/supervisors/list') || url.includes('/pages/profile/profile')) {
        uni.switchTab({ url })
      } else {
        uni.navigateTo({ url })
      }
    }
  }
}
</script>

<style scoped>
.container {
  padding: 30rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.header {
  margin-bottom: 30rpx;
}

.welcome {
  display: flex;
  align-items: center;
  gap: 20rpx;
}

.greeting {
  font-size: 36rpx;
  font-weight: 600;
  color: #333;
}

.role-tag {
  padding: 8rpx 20rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border-radius: 20rpx;
  font-size: 24rpx;
}

.quick-menu {
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
}

.menu-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 30rpx;
}

.menu-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 20rpx;
}

.menu-item {
  width: calc(33.33% - 14rpx);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15rpx;
}

.menu-icon {
  width: 100rpx;
  height: 100rpx;
  border-radius: 20rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40rpx;
}

.menu-text {
  font-size: 26rpx;
  color: #666;
}

.notice-section {
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 20rpx;
}

.notice-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.notice-item {
  display: flex;
  gap: 15rpx;
  padding: 15rpx 0;
  border-bottom: 1px solid #f0f0f0;
}

.notice-item:last-child {
  border-bottom: none;
}

.notice-dot {
  width: 12rpx;
  height: 12rpx;
  border-radius: 50%;
  background: #667eea;
  margin-top: 10rpx;
  flex-shrink: 0;
}

.notice-content {
  flex: 1;
}

.notice-title {
  font-size: 28rpx;
  color: #333;
  margin-bottom: 8rpx;
}

.notice-time {
  font-size: 24rpx;
  color: #999;
}
</style>
