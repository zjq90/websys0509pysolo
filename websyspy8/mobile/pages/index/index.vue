<template>
  <view class="index-container">
    <view class="header">
      <view class="greeting">
        <text class="hello">你好，{{ user.name }}</text>
        <text class="date">{{ currentDate }}</text>
      </view>
      <view class="avatar" @click="goToMine">
        <text class="avatar-icon">👤</text>
      </view>
    </view>

    <view class="stats-section">
      <view class="stat-card warning-card">
        <view class="stat-icon">⚠️</view>
        <view class="stat-info">
          <text class="stat-value">{{ stats.warningCount }}</text>
          <text class="stat-label">预警总数</text>
        </view>
      </view>
      <view class="stat-card unread-card">
        <view class="stat-icon">🔔</view>
        <view class="stat-info">
          <text class="stat-value">{{ stats.unreadCount }}</text>
          <text class="stat-label">未读预警</text>
        </view>
      </view>
      <view class="stat-card progress-card">
        <view class="stat-icon">📊</view>
        <view class="stat-info">
          <text class="stat-value">{{ stats.progressCount }}</text>
          <text class="stat-label">进行中流程</text>
        </view>
      </view>
    </view>

    <view class="quick-actions">
      <text class="section-title">快捷入口</text>
      <view class="action-grid">
        <view class="action-item" @click="goToWarnings">
          <view class="action-icon warning">📋</view>
          <text class="action-text">查看预警</text>
        </view>
        <view class="action-item" @click="goToProgress">
          <view class="action-icon progress">📈</view>
          <text class="action-text">我的进度</text>
        </view>
        <view class="action-item">
          <view class="action-icon calendar">📅</view>
          <text class="action-text">日程安排</text>
        </view>
        <view class="action-item" @click="goToMine">
          <view class="action-icon setting">⚙️</view>
          <text class="action-text">个人中心</text>
        </view>
      </view>
    </view>

    <view class="recent-section">
      <text class="section-title">最近预警</text>
      <view class="warning-list">
        <view 
          class="warning-item" 
          v-for="(item, index) in recentWarnings" 
          :key="index"
          @click="viewWarningDetail(item)"
        >
          <view class="warning-content">
            <view class="warning-title">
              <text>{{ item.title }}</text>
              <view 
                class="status-badge" 
                :class="{ unread: !item.is_read }"
                v-if="!item.is_read"
              >
                未读
              </view>
            </view>
            <text class="warning-desc">{{ item.content }}</text>
            <text class="warning-time">{{ item.send_time }}</text>
          </view>
          <view class="warning-arrow">›</view>
        </view>
        <view class="empty-tip" v-if="recentWarnings.length === 0">
          <text>暂无预警信息</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

const user = ref({
  name: '张三',
  role: 'student'
})

const stats = ref({
  warningCount: 3,
  unreadCount: 1,
  progressCount: 2
})

const recentWarnings = ref([
  {
    id: 1,
    title: '学业成绩预警',
    content: '您有课程成绩不及格，请及时关注并参加补考',
    category: '成绩',
    send_time: '2024-01-15 10:30',
    is_read: false
  },
  {
    id: 2,
    title: '学习进度预警',
    content: '您的培养计划进度滞后，请加快进度完成各项要求',
    category: '进度',
    send_time: '2024-01-14 14:20',
    is_read: true
  }
])

const currentDate = computed(() => {
  const now = new Date()
  const year = now.getFullYear()
  const month = now.getMonth() + 1
  const day = now.getDate()
  const weekDays = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']
  const weekDay = weekDays[now.getDay()]
  return `${year}年${month}月${day}日 ${weekDay}`
})

const goToWarnings = () => {
  uni.switchTab({
    url: '/pages/warnings/warnings'
  })
}

const goToProgress = () => {
  uni.switchTab({
    url: '/pages/progress/progress'
  })
}

const goToMine = () => {
  uni.switchTab({
    url: '/pages/mine/mine'
  })
}

const viewWarningDetail = (item) => {
  uni.showToast({
    title: '查看详情',
    icon: 'none'
  })
}

onMounted(() => {
  const userStr = uni.getStorageSync('user')
  if (userStr) {
    const userData = JSON.parse(userStr)
    user.value = userData
  }
})
</script>

<style scoped>
.index-container {
  min-height: 100vh;
  padding-bottom: 120rpx;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 60rpx 40rpx 40rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.greeting {
  flex: 1;
}

.hello {
  display: block;
  font-size: 40rpx;
  font-weight: bold;
  color: #fff;
  margin-bottom: 12rpx;
}

.date {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.8);
}

.avatar {
  width: 80rpx;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.avatar-icon {
  font-size: 40rpx;
}

.stats-section {
  display: flex;
  gap: 20rpx;
  padding: 0 40rpx;
  margin-top: -30rpx;
}

.stat-card {
  flex: 1;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx 20rpx;
  display: flex;
  align-items: center;
  gap: 16rpx;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.08);
}

.stat-icon {
  font-size: 40rpx;
}

.stat-info {
  flex: 1;
}

.stat-value {
  display: block;
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
}

.stat-label {
  font-size: 22rpx;
  color: #999;
}

.quick-actions {
  padding: 40rpx;
}

.section-title {
  display: block;
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 30rpx;
}

.action-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 30rpx;
}

.action-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16rpx;
}

.action-icon {
  width: 100rpx;
  height: 100rpx;
  border-radius: 20rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 44rpx;
}

.action-icon.warning {
  background: #fff5f5;
}

.action-icon.progress {
  background: #f0f9ff;
}

.action-icon.calendar {
  background: #f0fdf4;
}

.action-icon.setting {
  background: #faf5ff;
}

.action-text {
  font-size: 24rpx;
  color: #666;
}

.recent-section {
  padding: 0 40rpx;
}

.warning-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.warning-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 2rpx solid #f5f5f5;
}

.warning-item:last-child {
  border-bottom: none;
}

.warning-content {
  flex: 1;
}

.warning-title {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-bottom: 12rpx;
}

.warning-title text {
  font-size: 28rpx;
  font-weight: 500;
  color: #333;
}

.status-badge {
  font-size: 20rpx;
  padding: 4rpx 12rpx;
  border-radius: 20rpx;
  background: #f0f0f0;
  color: #999;
}

.status-badge.unread {
  background: #fff5f5;
  color: #f56c6c;
}

.warning-desc {
  display: block;
  font-size: 24rpx;
  color: #666;
  margin-bottom: 12rpx;
  line-height: 1.5;
}

.warning-time {
  font-size: 22rpx;
  color: #999;
}

.warning-arrow {
  font-size: 36rpx;
  color: #ccc;
  margin-left: 20rpx;
}

.empty-tip {
  padding: 60rpx;
  text-align: center;
  color: #999;
  font-size: 26rpx;
}
</style>
