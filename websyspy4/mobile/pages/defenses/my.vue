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
        :class="{ active: activeTab === 'completed' }"
        @click="activeTab = 'completed'"
      >
        已完成
      </view>
    </view>
    
    <view class="defense-list" v-if="defenses.length > 0">
      <view 
        class="defense-card" 
        v-for="defense in defenses" 
        :key="defense.id"
      >
        <view class="card-header">
          <text class="defense-type">{{ getDefenseTypeText(defense.defense_type) }}</text>
          <view class="status-tag" :class="getStatusClass(defense.status)">
            {{ getStatusText(defense.status) }}
          </view>
        </view>
        <view class="card-body">
          <view class="thesis-title">{{ defense.thesis_title }}</view>
          <view class="info-row">
            <text class="label">申请日期：</text>
            <text class="value">{{ formatDate(defense.application_date) }}</text>
          </view>
          <view class="info-row" v-if="defense.defense_date">
            <text class="label">答辩日期：</text>
            <text class="value">{{ formatDate(defense.defense_date) }}</text>
          </view>
          <view class="info-row" v-if="defense.score !== null">
            <text class="label">答辩成绩：</text>
            <text class="value highlight">{{ defense.score }}分</text>
          </view>
        </view>
        <view class="card-footer" v-if="defense.status === 'pending'">
          <button class="btn-cancel" size="mini" @click="handleCancel(defense)">
            取消申请
          </button>
        </view>
      </view>
    </view>
    
    <view class="empty-state" v-else>
      <text class="empty-icon">📭</text>
      <text class="empty-text">暂无答辩记录</text>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      activeTab: 'all',
      defenses: []
    }
  },
  onLoad() {
    this.fetchDefenses()
  },
  onPullDownRefresh() {
    this.fetchDefenses().finally(() => {
      uni.stopPullDownRefresh()
    })
  },
  methods: {
    async fetchDefenses() {
      try {
        const res = await request({
          url: '/defenses',
          method: 'GET'
        })
        this.defenses = res
      } catch (err) {
        console.error(err)
      }
    },
    getDefenseTypeText(type) {
      const typeMap = {
        pre: '预答辩',
        final: '正式答辩'
      }
      return typeMap[type] || type
    },
    getStatusClass(status) {
      const classMap = {
        pending: 'status-warning',
        supervisor_approved: 'status-info',
        approved: 'status-success',
        completed: 'status-success',
        rejected: 'status-danger'
      }
      return classMap[status] || 'status-info'
    },
    getStatusText(status) {
      const textMap = {
        pending: '待导师审核',
        supervisor_approved: '待学院审核',
        approved: '已通过',
        completed: '已完成',
        rejected: '已拒绝'
      }
      return textMap[status] || status
    },
    formatDate(dateStr) {
      if (!dateStr) return '-'
      const date = new Date(dateStr)
      return `${date.getFullYear()}-${String(date.getMonth() + 1).padStart(2, '0')}-${String(date.getDate()).padStart(2, '0')}`
    },
    handleCancel(defense) {
      uni.showModal({
        title: '提示',
        content: '确定要取消该答辩申请吗？',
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

.defense-list {
  padding: 0 20rpx;
}

.defense-card {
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

.defense-type {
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
  background: #ecf5ff;
  color: #409eff;
}

.card-body {
  padding: 30rpx;
}

.thesis-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 20rpx;
  line-height: 1.5;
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
  width: 140rpx;
}

.value {
  font-size: 26rpx;
  color: #333;
  flex: 1;
}

.value.highlight {
  color: #67c23a;
  font-weight: 600;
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
