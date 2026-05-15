<template>
  <view class="container">
    <view class="tab-bar">
      <view 
        class="tab-item" 
        :class="{ active: activeTab === 'all' }"
        @click="activeTab = 'all'"
      >
        全部
      </view>
      <view 
        class="tab-item" 
        :class="{ active: activeTab === 'pending' }"
        @click="activeTab = 'pending'"
      >
        待审核
      </view>
      <view 
        class="tab-item" 
        :class="{ active: activeTab === 'approved' }"
        @click="activeTab = 'approved'"
      >
        已通过
      </view>
    </view>
    
    <view class="application-list" v-if="applications.length > 0">
      <view 
        class="application-card" 
        v-for="app in applications" 
        :key="app.id"
      >
        <view class="card-header">
          <text class="schedule-name">{{ app.schedule?.name }}</text>
          <view class="status-tag" :class="getStatusClass(app.final_status)">
            {{ getStatusText(app.final_status) }}
          </view>
        </view>
        <view class="card-body">
          <view class="info-row">
            <text class="label">导师：</text>
            <text class="value">{{ app.supervisor?.user?.real_name }}</text>
          </view>
          <view class="info-row">
            <text class="label">申请时间：</text>
            <text class="value">{{ formatDate(app.created_at) }}</text>
          </view>
        </view>
        <view class="card-footer" v-if="app.final_status === 'pending'">
          <button class="btn-cancel" size="mini" @click="handleCancel(app)">
            取消申请
          </button>
        </view>
      </view>
    </view>
    
    <view class="empty-state" v-else>
      <text class="empty-icon">📭</text>
      <text class="empty-text">暂无申请记录</text>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      activeTab: 'all',
      applications: []
    }
  },
  onLoad() {
    this.fetchApplications()
  },
  onPullDownRefresh() {
    this.fetchApplications().finally(() => {
      uni.stopPullDownRefresh()
    })
  },
  methods: {
    async fetchApplications() {
      try {
        const res = await request({
          url: '/selection/applications',
          method: 'GET'
        })
        this.applications = res
      } catch (err) {
        console.error(err)
      }
    },
    getStatusClass(status) {
      const classMap = {
        pending: 'status-warning',
        approved: 'status-success',
        rejected: 'status-danger'
      }
      return classMap[status] || 'status-info'
    },
    getStatusText(status) {
      const textMap = {
        pending: '待审核',
        approved: '已通过',
        rejected: '已拒绝'
      }
      return textMap[status] || status
    },
    formatDate(dateStr) {
      if (!dateStr) return '-'
      const date = new Date(dateStr)
      return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
    },
    handleCancel(app) {
      uni.showModal({
        title: '提示',
        content: '确定要取消该申请吗？',
        success: (res) => {
          if (res.confirm) {
            uni.showToast({
              title: '取消成功',
              icon: 'success'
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

.tab-bar {
  display: flex;
  background: #fff;
  margin-bottom: 20rpx;
}

.tab-item {
  flex: 1;
  text-align: center;
  padding: 30rpx 0;
  font-size: 28rpx;
  color: #666;
  position: relative;
}

.tab-item.active {
  color: #667eea;
  font-weight: 600;
}

.tab-item.active::after {
  content: '';
  position: absolute;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 60rpx;
  height: 6rpx;
  background: #667eea;
  border-radius: 3rpx;
}

.application-list {
  padding: 0 20rpx;
}

.application-card {
  background: #fff;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  overflow: hidden;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1px solid #f0f0f0;
}

.schedule-name {
  font-size: 30rpx;
  font-weight: 600;
  color: #333;
}

.status-tag {
  padding: 8rpx 16rpx;
  border-radius: 6rpx;
  font-size: 22rpx;
}

.status-warning {
  background: #fdf6ec;
  color: #e6a23c;
}

.status-success {
  background: #f0f9eb;
  color: #67c23a;
}

.status-danger {
  background: #fef0f0;
  color: #f56c6c;
}

.status-info {
  background: #f4f4f5;
  color: #909399;
}

.card-body {
  padding: 30rpx;
}

.info-row {
  display: flex;
  margin-bottom: 15rpx;
}

.info-row:last-child {
  margin-bottom: 0;
}

.label {
  font-size: 26rpx;
  color: #999;
  width: 120rpx;
}

.value {
  font-size: 26rpx;
  color: #333;
  flex: 1;
}

.card-footer {
  padding: 20rpx 30rpx;
  border-top: 1px solid #f0f0f0;
  display: flex;
  justify-content: flex-end;
}

.btn-cancel {
  background: #fff;
  color: #f56c6c;
  border: 1px solid #f56c6c;
  border-radius: 6rpx;
  font-size: 24rpx;
  padding: 10rpx 20rpx;
}

.empty-state {
  text-align: center;
  padding: 100rpx 0;
}

.empty-icon {
  font-size: 100rpx;
  display: block;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}
</style>
