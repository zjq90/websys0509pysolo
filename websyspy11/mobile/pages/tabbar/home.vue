<template>
  <view class="home-container">
    <view class="header">
      <view class="user-info">
        <view class="avatar">
          <text>{{ user?.name?.charAt(0) || '用' }}</text>
        </view>
        <view class="user-text">
          <text class="username">{{ user?.name || '用户' }}</text>
          <text class="user-type">{{ user?.user_type || '' }}</text>
        </view>
      </view>
      <view class="date-info">
        <text class="date">{{ currentDate }}</text>
        <text class="weekday">{{ currentWeekday }}</text>
      </view>
    </view>
    
    <view class="stats-row">
      <view class="stat-item">
        <text class="stat-value">{{ stats.todayMeetings }}</text>
        <text class="stat-label">今日会议</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.checkedIn }}</text>
        <text class="stat-label">已打卡</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.pendingLeave }}</text>
        <text class="stat-label">待审批</text>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">快捷操作</text>
      </view>
      <view class="quick-actions">
        <view class="action-item" @click="goToCheckin">
          <view class="action-icon scan">
            <text>📱</text>
          </view>
          <text class="action-label">扫码打卡</text>
        </view>
        <view class="action-item" @click="goToLocation">
          <view class="action-icon location">
            <text>📍</text>
          </view>
          <text class="action-label">定位打卡</text>
        </view>
        <view class="action-item" @click="goToApplyLeave">
          <view class="action-icon leave">
            <text>📝</text>
          </view>
          <text class="action-label">请假申请</text>
        </view>
        <view class="action-item" @click="goToAttendance">
          <view class="action-icon record">
            <text>📊</text>
          </view>
          <text class="action-label">考勤记录</text>
        </view>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">今日会议</text>
        <text class="section-more" @click="goToMeetings">查看全部</text>
      </view>
      <view class="meeting-list">
        <view class="meeting-item" v-for="item in todayMeetings" :key="item.id" @click="goToDetail(item.id)">
          <view class="meeting-time">
            <text class="start-time">{{ formatTime(item.start_time) }}</text>
            <text class="end-time">{{ formatTime(item.end_time) }}</text>
          </view>
          <view class="meeting-info">
            <text class="meeting-name">{{ item.name }}</text>
            <text class="meeting-location">{{ item.location }}</text>
          </view>
          <view class="meeting-status">
            <text :class="'status-' + (item.has_checked_in ? 'checked' : 'unchecked')">
              {{ item.has_checked_in ? '已打卡' : '未打卡' }}
            </text>
          </view>
        </view>
        <view class="empty-state" v-if="!todayMeetings.length">
          <text class="empty-icon">📅</text>
          <text class="empty-text">今日暂无会议</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      user: null,
      stats: {
        todayMeetings: 0,
        checkedIn: 0,
        pendingLeave: 0
      },
      todayMeetings: []
    }
  },
  computed: {
    currentDate() {
      const now = new Date()
      return `${now.getMonth() + 1}月${now.getDate()}日`
    },
    currentWeekday() {
      const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六']
      return weekdays[new Date().getDay()]
    }
  },
  onLoad() {
    this.loadUserInfo()
    this.loadTodayMeetings()
  },
  onShow() {
    this.loadTodayMeetings()
  },
  methods: {
    loadUserInfo() {
      const userStr = uni.getStorageSync('user')
      if (userStr) {
        this.user = JSON.parse(userStr)
      }
    },
    async loadTodayMeetings() {
      try {
        const token = uni.getStorageSync('token')
        const res = await uni.request({
          url: '/api/meetings/today',
          method: 'GET',
          header: {
            'Authorization': `Bearer ${token}`
          }
        })
        
        if (res.data) {
          this.todayMeetings = res.data
          this.stats.todayMeetings = res.data.length
          this.stats.checkedIn = res.data.filter(m => m.has_checked_in).length
        }
      } catch (error) {
        console.error('加载今日会议失败:', error)
      }
    },
    formatTime(timeStr) {
      if (!timeStr) return ''
      const match = timeStr.match(/T(\d{2}:\d{2})/)
      return match ? match[1] : timeStr.substring(11, 16)
    },
    goToCheckin() {
      uni.navigateTo({
        url: '/pages/checkin/checkin'
      })
    },
    goToLocation() {
      uni.showToast({
        title: '正在获取位置信息...',
        icon: 'loading'
      })
      uni.getLocation({
        type: 'gcj02',
        success: (res) => {
          uni.navigateTo({
            url: `/pages/checkin/checkin?lat=${res.latitude}&lng=${res.longitude}`
          })
        },
        fail: () => {
          uni.showToast({
            title: '获取位置失败',
            icon: 'none'
          })
        }
      })
    },
    goToApplyLeave() {
      uni.navigateTo({
        url: '/pages/leave/apply'
      })
    },
    goToAttendance() {
      uni.switchTab({
        url: '/pages/tabbar/attendance'
      })
    },
    goToMeetings() {
      uni.switchTab({
        url: '/pages/tabbar/attendance'
      })
    },
    goToDetail(id) {
      uni.navigateTo({
        url: `/pages/meetings/detail?id=${id}`
      })
    }
  }
}
</script>

<style scoped>
.home-container {
  min-height: 100vh;
  background: #f5f7fa;
  padding-bottom: 40rpx;
}

.header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 60rpx 40rpx 80rpx;
  color: #fff;
}

.user-info {
  display: flex;
  align-items: center;
  margin-bottom: 30rpx;
}

.avatar {
  width: 100rpx;
  height: 100rpx;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 40rpx;
  font-weight: bold;
  margin-right: 24rpx;
}

.user-text {
  display: flex;
  flex-direction: column;
}

.username {
  font-size: 36rpx;
  font-weight: bold;
  margin-bottom: 8rpx;
}

.user-type {
  font-size: 24rpx;
  opacity: 0.9;
}

.date-info {
  display: flex;
  align-items: baseline;
}

.date {
  font-size: 48rpx;
  font-weight: bold;
  margin-right: 20rpx;
}

.weekday {
  font-size: 28rpx;
  opacity: 0.9;
}

.stats-row {
  display: flex;
  margin: -40rpx 30rpx 30rpx;
  background: #fff;
  border-radius: 20rpx;
  padding: 40rpx 0;
  box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.08);
}

.stat-item {
  flex: 1;
  text-align: center;
  border-right: 2rpx solid #f0f0f0;
}

.stat-item:last-child {
  border-right: none;
}

.stat-value {
  display: block;
  font-size: 48rpx;
  font-weight: bold;
  color: #667eea;
  margin-bottom: 8rpx;
}

.stat-label {
  font-size: 24rpx;
  color: #909399;
}

.section {
  padding: 0 30rpx;
  margin-bottom: 30rpx;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #303133;
}

.section-more {
  font-size: 24rpx;
  color: #409eff;
}

.quick-actions {
  display: flex;
  background: #fff;
  border-radius: 20rpx;
  padding: 40rpx 0;
}

.action-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.action-icon {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 44rpx;
  margin-bottom: 16rpx;
}

.action-icon.scan {
  background: #ecf5ff;
}

.action-icon.location {
  background: #f0f9ff;
}

.action-icon.leave {
  background: #fef0f0;
}

.action-icon.record {
  background: #f0f9eb;
}

.action-label {
  font-size: 24rpx;
  color: #606266;
}

.meeting-list {
  background: #fff;
  border-radius: 20rpx;
  overflow: hidden;
}

.meeting-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 2rpx solid #f5f7fa;
}

.meeting-item:last-child {
  border-bottom: none;
}

.meeting-time {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 120rpx;
  padding-right: 30rpx;
  border-right: 4rpx solid #e4e7ed;
  margin-right: 30rpx;
}

.start-time {
  font-size: 28rpx;
  font-weight: bold;
  color: #303133;
}

.end-time {
  font-size: 22rpx;
  color: #909399;
}

.meeting-info {
  flex: 1;
}

.meeting-name {
  display: block;
  font-size: 28rpx;
  font-weight: 500;
  color: #303133;
  margin-bottom: 8rpx;
}

.meeting-location {
  font-size: 24rpx;
  color: #909399;
}

.meeting-status {
  margin-left: 20rpx;
}

.status-checked {
  font-size: 24rpx;
  color: #67c23a;
}

.status-unchecked {
  font-size: 24rpx;
  color: #e6a23c;
}

.empty-state {
  padding: 80rpx 0;
  text-align: center;
}

.empty-icon {
  display: block;
  font-size: 80rpx;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #909399;
}
</style>
