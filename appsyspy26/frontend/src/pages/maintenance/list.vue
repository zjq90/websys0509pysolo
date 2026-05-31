<template>
  <view class="page">
    <view class="filter-bar">
      <view class="filter-tabs">
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === '' }"
          @click="statusFilter = ''; loadRecords()"
        >
          全部
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'pending' }"
          @click="statusFilter = 'pending'; loadRecords()"
        >
          待处理
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'processing' }"
          @click="statusFilter = 'processing'; loadRecords()"
        >
          处理中
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'completed' }"
          @click="statusFilter = 'completed'; loadRecords()"
        >
          已完成
        </view>
      </view>
    </view>

    <view class="stats-bar">
      <view class="stat-item">
        <text class="stat-value text-warning">{{ stats.pending }}</text>
        <text class="stat-label">待处理</text>
      </view>
      <view class="stat-item">
        <text class="stat-value text-primary">{{ stats.processing }}</text>
        <text class="stat-label">处理中</text>
      </view>
      <view class="stat-item">
        <text class="stat-value text-success">{{ stats.completed }}</text>
        <text class="stat-label">已完成</text>
      </view>
      <view class="stat-item">
        <text class="stat-value text-danger">¥{{ formatMoney(stats.total_cost) }}</text>
        <text class="stat-label">总费用</text>
      </view>
    </view>

    <view class="record-list">
      <view 
        class="record-item card" 
        v-for="record in records" 
        :key="record.id"
        @click="goToDetail(record.id)"
      >
        <view class="record-header">
          <view class="record-title-row">
            <text class="record-title">{{ record.title }}</text>
            <text class="status-tag" :class="record.status">{{ getStatusText(record.status) }}</text>
          </view>
          <text class="record-property">{{ record.property_address }} · {{ record.tenant_name || '无' }}</text>
        </view>
        
        <view class="record-desc">
          {{ record.description }}
        </view>

        <view class="record-meta">
          <view class="meta-item">
            <text class="meta-icon">📅</text>
            <text class="meta-text">{{ formatDate(record.reported_date) }}</text>
          </view>
          <view class="meta-item" v-if="record.cost > 0">
            <text class="meta-icon">💰</text>
            <text class="meta-text">¥{{ formatMoney(record.cost) }}</text>
          </view>
          <view class="meta-item" v-if="record.priority">
            <text class="meta-icon">{{ record.priority === 'high' ? '🔴' : record.priority === 'medium' ? '🟡' : '🟢' }}</text>
            <text class="meta-text">{{ getPriorityText(record.priority) }}</text>
          </view>
        </view>

        <view class="record-actions" v-if="record.status !== 'completed'">
          <button 
            class="action-btn" 
            size="mini"
            @click.stop="updateStatus(record)"
          >
            {{ record.status === 'pending' ? '开始处理' : '标记完成' }}
          </button>
        </view>
      </view>
    </view>

    <view v-if="records.length === 0" class="empty-state">
      <text class="empty-icon">🔧</text>
      <text class="empty-text">暂无维修记录</text>
      <view class="empty-btn" @click="goToAdd">添加记录</view>
    </view>

    <view class="fab-btn" @click="goToAdd">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import api from '@/utils/api.js'
import { formatMoney, formatDate } from '@/utils/format.js'

export default {
  setup() {
    const records = ref([])
    const statusFilter = ref('')
    const stats = ref({
      pending: 0,
      processing: 0,
      completed: 0,
      total_cost: 0
    })

    const loadRecords = async () => {
      try {
        const params = {}
        if (statusFilter.value) params.status = statusFilter.value
        const res = await api.getMaintenanceRecords(params)
        records.value = res
        calculateStats()
      } catch (e) {
        console.error('加载记录失败', e)
      }
    }

    const calculateStats = () => {
      const all = records.value
      stats.value = {
        pending: all.filter(r => r.status === 'pending').length,
        processing: all.filter(r => r.status === 'processing').length,
        completed: all.filter(r => r.status === 'completed').length,
        total_cost: all.reduce((sum, r) => sum + (r.cost || 0), 0)
      }
    }

    const getStatusText = (status) => {
      const map = {
        pending: '待处理',
        processing: '处理中',
        completed: '已完成',
        cancelled: '已取消'
      }
      return map[status] || status
    }

    const getPriorityText = (priority) => {
      const map = {
        high: '紧急',
        medium: '一般',
        low: '低'
      }
      return map[priority] || '一般'
    }

    const updateStatus = async (record) => {
      let newStatus = record.status
      if (record.status === 'pending') {
        newStatus = 'processing'
      } else if (record.status === 'processing') {
        newStatus = 'completed'
      }

      uni.showModal({
        title: '确认操作',
        content: `确定要${newStatus === 'processing' ? '开始处理' : '标记完成'}吗？`,
        success: async (res) => {
          if (res.confirm) {
            try {
              await api.updateMaintenanceRecord(record.id, { status: newStatus })
              uni.showToast({ title: '操作成功', icon: 'success' })
              loadRecords()
            } catch (e) {
              uni.showToast({ title: '操作失败', icon: 'none' })
            }
          }
        }
      })
    }

    const goToAdd = () => {
      uni.navigateTo({ url: '/pages/maintenance/add' })
    }

    const goToDetail = (id) => {
      uni.navigateTo({ url: `/pages/maintenance/detail?id=${id}` })
    }

    onShow(() => {
      loadRecords()
    })

    onMounted(() => {
      loadRecords()
    })

    return {
      records,
      statusFilter,
      stats,
      loadRecords,
      getStatusText,
      getPriorityText,
      updateStatus,
      goToAdd,
      goToDetail,
      formatMoney,
      formatDate
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 120rpx;
  min-height: 100vh;
}

.filter-bar {
  background: #fff;
  padding: 20rpx;
  position: sticky;
  top: 0;
  z-index: 100;

  .filter-tabs {
    display: flex;
    background: #f5f5f5;
    border-radius: 40rpx;
    padding: 6rpx;
  }

  .filter-tab {
    flex: 1;
    text-align: center;
    padding: 14rpx 0;
    font-size: 26rpx;
    color: #666;
    border-radius: 34rpx;
    transition: all 0.3s;
    
    &.active {
      background: #fff;
      color: #e53935;
      font-weight: bold;
      box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.1);
    }
  }
}

.stats-bar {
  display: flex;
  background: #fff;
  padding: 20rpx;
  margin-bottom: 10rpx;

  .stat-item {
    flex: 1;
    text-align: center;
  }

  .stat-value {
    display: block;
    font-size: 32rpx;
    font-weight: bold;
    margin-bottom: 5rpx;
  }

  .stat-label {
    font-size: 22rpx;
    color: #999;
  }
}

.record-list {
  padding: 10rpx 20rpx;

  .record-item {
    margin-bottom: 15rpx;
  }
}

.record-header {
  margin-bottom: 15rpx;

  .record-title-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8rpx;
  }

  .record-title {
    font-size: 30rpx;
    font-weight: bold;
    color: #333;
    flex: 1;
    margin-right: 15rpx;
  }

  .status-tag {
    padding: 4rpx 12rpx;
    border-radius: 16rpx;
    font-size: 22rpx;
    flex-shrink: 0;
    
    &.pending { background: #fff3e0; color: #fb8c00; }
    &.processing { background: #e3f2fd; color: #1e88e5; }
    &.completed { background: #e8f5e9; color: #43a047; }
    &.cancelled { background: #f5f5f5; color: #999; }
  }

  .record-property {
    font-size: 24rpx;
    color: #999;
  }
}

.record-desc {
  font-size: 26rpx;
  color: #666;
  line-height: 1.5;
  margin-bottom: 15rpx;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.record-meta {
  display: flex;
  gap: 20rpx;
  margin-bottom: 15rpx;
  flex-wrap: wrap;

  .meta-item {
    display: flex;
    align-items: center;
    gap: 5rpx;
  }

  .meta-icon {
    font-size: 24rpx;
  }

  .meta-text {
    font-size: 24rpx;
    color: #999;
  }
}

.record-actions {
  padding-top: 15rpx;
  border-top: 1rpx solid #f5f5f5;

  .action-btn {
    background: #e53935;
    color: #fff;
    font-size: 24rpx;
    border-radius: 30rpx;
    padding: 10rpx 30rpx;
    border: none;
  }
}

.fab-btn {
  position: fixed;
  right: 40rpx;
  bottom: 120rpx;
  width: 110rpx;
  height: 110rpx;
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 20rpx rgba(229, 57, 53, 0.4);
  z-index: 999;

  .fab-icon {
    color: #fff;
    font-size: 60rpx;
    font-weight: 300;
    line-height: 1;
  }
}

.empty-state {
  padding: 150rpx 40rpx;
  text-align: center;

  .empty-icon {
    font-size: 120rpx;
    display: block;
    margin-bottom: 30rpx;
    opacity: 0.3;
  }

  .empty-text {
    font-size: 30rpx;
    color: #999;
    display: block;
    margin-bottom: 40rpx;
  }

  .empty-btn {
    display: inline-block;
    padding: 20rpx 60rpx;
    background: #e53935;
    color: #fff;
    border-radius: 40rpx;
    font-size: 30rpx;
  }
}
</style>
