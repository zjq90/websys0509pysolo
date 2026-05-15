<template>
  <view class="container">
    <view class="welcome-card">
      <view class="welcome-header">
        <text class="welcome-title">🎓 欢迎报考</text>
        <text class="welcome-date">{{ currentDate }}</text>
      </view>
      <view class="welcome-content">
        <text class="welcome-text">研究生招生管理系统</text>
        <text class="welcome-desc">实时了解招生动态，便捷办理各项业务</text>
      </view>
    </view>

    <view class="quick-menu">
      <view class="menu-title">快捷入口</view>
      <view class="menu-grid">
        <view class="menu-item" @click="navTo('/pages/admission/admission')">
          <view class="menu-icon">📋</view>
          <text class="menu-text">招生信息</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/tutor/tutor')">
          <view class="menu-icon">👨‍🏫</view>
          <text class="menu-text">导师风采</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/application/application')">
          <view class="menu-icon">📝</view>
          <text class="menu-text">报名申请</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/score/score')">
          <view class="menu-icon">📊</view>
          <text class="menu-text">成绩查询</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/notice/notice')">
          <view class="menu-icon">📢</view>
          <text class="menu-text">通知公告</text>
        </view>
        <view class="menu-item" @click="navTo('/pages/faq/faq')">
          <view class="menu-icon">💬</view>
          <text class="menu-text">在线问答</text>
        </view>
      </view>
    </view>

    <view class="notice-card">
      <view class="card-header">
        <text class="card-title">最新通知</text>
        <text class="card-more" @click="navTo('/pages/notice/notice')">查看更多 ></text>
      </view>
      <view class="notice-list">
        <view class="notice-item" v-for="item in notices" :key="item.id">
          <view class="notice-dot"></view>
          <text class="notice-text">{{ item.title }}</text>
        </view>
      </view>
    </view>

    <view class="status-card">
      <view class="card-header">
        <text class="card-title">我的状态</text>
      </view>
      <view class="status-grid">
        <view class="status-item">
          <text class="status-label">报名状态</text>
          <text class="status-value text-success">未报名</text>
        </view>
        <view class="status-item">
          <text class="status-label">审核状态</text>
          <text class="status-value text-info">待审核</text>
        </view>
        <view class="status-item">
          <text class="status-label">成绩状态</text>
          <text class="status-value text-warning">未发布</text>
        </view>
        <view class="status-item">
          <text class="status-label">录取状态</text>
          <text class="status-value text-info">待录取</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const currentDate = ref('')
const notices = ref([
  { id: 1, title: '2024年硕士研究生招生简章发布' },
  { id: 2, title: '初试成绩查询通知' },
  { id: 3, title: '复试安排通知' }
])

const navTo = (url) => {
  uni.navigateTo({ url })
}

onMounted(() => {
  const now = new Date()
  currentDate.value = `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日`
})
</script>

<style scoped>
.container {
  padding: 20rpx;
  padding-bottom: 40rpx;
}

.welcome-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 24rpx;
  padding: 40rpx;
  margin-bottom: 30rpx;
  color: white;
}

.welcome-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30rpx;
}

.welcome-title {
  font-size: 36rpx;
  font-weight: bold;
}

.welcome-date {
  font-size: 24rpx;
  opacity: 0.9;
}

.welcome-content {
  text-align: center;
}

.welcome-text {
  display: block;
  font-size: 40rpx;
  font-weight: bold;
  margin-bottom: 16rpx;
}

.welcome-desc {
  display: block;
  font-size: 26rpx;
  opacity: 0.9;
}

.quick-menu {
  margin-bottom: 30rpx;
}

.menu-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 24rpx;
  padding-left: 10rpx;
}

.menu-grid {
  display: flex;
  flex-wrap: wrap;
  background: white;
  border-radius: 24rpx;
  padding: 20rpx 0;
}

.menu-item {
  width: 33.33%;
  text-align: center;
  padding: 30rpx 0;
}

.menu-icon {
  font-size: 60rpx;
  margin-bottom: 12rpx;
}

.menu-text {
  font-size: 26rpx;
  color: #333;
}

.notice-card, .status-card {
  background: white;
  border-radius: 24rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30rpx;
}

.card-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.card-more {
  font-size: 24rpx;
  color: #999;
}

.notice-list {
  padding-left: 10rpx;
}

.notice-item {
  display: flex;
  align-items: center;
  padding: 20rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
}

.notice-item:last-child {
  border-bottom: none;
}

.notice-dot {
  width: 12rpx;
  height: 12rpx;
  background: #409EFF;
  border-radius: 50%;
  margin-right: 20rpx;
}

.notice-text {
  flex: 1;
  font-size: 28rpx;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.status-grid {
  display: flex;
  flex-wrap: wrap;
}

.status-item {
  width: 50%;
  padding: 20rpx 0;
  text-align: center;
}

.status-label {
  display: block;
  font-size: 26rpx;
  color: #999;
  margin-bottom: 10rpx;
}

.status-value {
  display: block;
  font-size: 28rpx;
  font-weight: 500;
}
</style>
