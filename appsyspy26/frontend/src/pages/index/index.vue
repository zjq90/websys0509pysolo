<template>
  <view class="page">
    <view class="header-card">
      <view class="header-top">
        <text class="greeting">您好，房东</text>
        <text class="date">{{ currentDate }}</text>
      </view>
      
      <view class="stats-grid">
        <view class="stat-item" @click="goToBills('unpaid')">
          <text class="stat-value text-danger">{{ formatMoney(stats.total_unpaid) }}</text>
          <text class="stat-label">待收总额</text>
        </view>
        <view class="stat-item" @click="goToBills('overdue')">
          <text class="stat-value text-danger">{{ formatMoney(stats.total_overdue) }}</text>
          <text class="stat-label">欠租总额</text>
        </view>
        <view class="stat-item" @click="goToBills('paid')">
          <text class="stat-value text-success">{{ formatMoney(stats.month_income) }}</text>
          <text class="stat-label">本月已收</text>
        </view>
        <view class="stat-item">
          <text class="stat-value text-primary">{{ formatMoney(stats.month_expected) }}</text>
          <text class="stat-label">本月应收</text>
        </view>
      </view>
    </view>

    <view class="quick-actions card">
      <view class="action-title">快捷操作</view>
      <view class="action-grid">
        <view class="action-item" @click="goToAddProperty">
          <view class="action-icon icon-property">🏠</view>
          <text class="action-text">添加房源</text>
        </view>
        <view class="action-item" @click="goToAddTenant">
          <view class="action-icon icon-tenant">👤</view>
          <text class="action-text">添加租客</text>
        </view>
        <view class="action-item" @click="goToGenerateBills">
          <view class="action-icon icon-bill">📄</view>
          <text class="action-text">生成账单</text>
        </view>
        <view class="action-item" @click="goToBatchReminder">
          <view class="action-icon icon-reminder">📢</view>
          <text class="action-text">批量催缴</text>
        </view>
      </view>
    </view>

    <view class="section card">
      <view class="section-header">
        <text class="section-title">账单概览</text>
        <view class="section-more" @click="goToBills">
          <text class="text-sm text-muted">查看全部</text>
          <text class="arrow">›</text>
        </view>
      </view>
      
      <view class="bill-stats">
        <view class="bill-stat">
          <text class="bill-stat-value text-warning">{{ stats.pending_rent_count }}</text>
          <text class="bill-stat-label">待收笔数</text>
        </view>
        <view class="bill-stat">
          <text class="bill-stat-value text-danger">{{ stats.overdue_count }}</text>
          <text class="bill-stat-label">逾期笔数</text>
        </view>
        <view class="bill-stat">
          <text class="bill-stat-value text-primary">{{ stats.active_contracts }}</text>
          <text class="bill-stat-label">在租房源</text>
        </view>
      </view>

      <view class="bill-list" v-if="recentBills.length > 0">
        <view 
          class="bill-item" 
          v-for="bill in recentBills" 
          :key="bill.id"
          @click="goToBillDetail(bill.id)"
        >
          <view class="bill-info">
            <text class="bill-tenant">{{ bill.tenant_name }}</text>
            <text class="bill-address text-sm text-muted">{{ bill.property_address }}</text>
            <text class="bill-period text-xs text-muted">{{ formatDate(bill.period_start) }} ~ {{ formatDate(bill.period_end) }}</text>
          </view>
          <view class="bill-amount">
            <text class="amount">¥{{ formatMoney(bill.total_amount) }}</text>
            <text class="tag" :class="getStatusClass(bill.status)">{{ getStatusText(bill.status) }}</text>
          </view>
        </view>
      </view>
      <view v-else class="empty-state">
        <text class="empty-text">暂无账单数据</text>
      </view>
    </view>

    <view class="section card">
      <view class="section-header">
        <text class="section-title">近期提醒</text>
        <view class="badge" v-if="stats.upcoming_reminders > 0">{{ stats.upcoming_reminders }}</view>
      </view>
      
      <view class="reminder-list" v-if="upcomingReminders.length > 0">
        <view 
          class="reminder-item" 
          v-for="reminder in upcomingReminders" 
          :key="reminder.id"
        >
          <view class="reminder-icon" :class="reminder.reminder_type">
            {{ reminder.reminder_type === 'overdue_reminder' ? '⚠️' : reminder.reminder_type === 'contract_expiry' ? '📅' : '💡' }}
          </view>
          <view class="reminder-content">
            <text class="reminder-title">{{ reminder.title }}</text>
            <text class="reminder-desc text-sm text-muted">{{ reminder.content }}</text>
            <text class="reminder-date text-xs text-muted">{{ formatDate(reminder.reminder_date) }}</text>
          </view>
          <view class="reminder-action" @click="sendReminder(reminder)">
            <text class="text-primary text-sm">催缴</text>
          </view>
        </view>
      </view>
      <view v-else class="empty-state">
        <text class="empty-text">暂无提醒</text>
      </view>
    </view>

    <view class="section card" v-if="stats.expiring_contracts > 0">
      <view class="section-header">
        <text class="section-title">即将到期合同</text>
        <view class="badge badge-warning">{{ stats.expiring_contracts }}</view>
      </view>
      <view class="contract-tip">
        <text class="tip-text">有 {{ stats.expiring_contracts }} 份合同将在30天内到期，请及时联系租客确认续约</text>
      </view>
    </view>
  </view>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '@/utils/api.js'
import { formatMoney, formatDate, getStatusText, getStatusClass } from '@/utils/format.js'

export default {
  setup() {
    const currentDate = ref('')
    const stats = ref({
      total_properties: 0,
      total_tenants: 0,
      active_contracts: 0,
      pending_rent_count: 0,
      overdue_count: 0,
      total_unpaid: 0,
      total_overdue: 0,
      month_income: 0,
      month_expected: 0,
      upcoming_reminders: 0,
      expiring_contracts: 0
    })
    const recentBills = ref([])
    const upcomingReminders = ref([])

    const loadDashboardData = async () => {
      try {
        const res = await api.getDashboardStats()
        stats.value = res
      } catch (e) {
        console.error('加载统计数据失败', e)
      }
    }

    const loadRecentBills = async () => {
      try {
        const res = await api.getBills({ limit: 5, status: 'unpaid' })
        recentBills.value = res
      } catch (e) {
        console.error('加载账单失败', e)
      }
    }

    const loadReminders = async () => {
      try {
        const res = await api.getReminders({ is_sent: false, limit: 5 })
        upcomingReminders.value = res
      } catch (e) {
        console.error('加载提醒失败', e)
      }
    }

    const refresh = () => {
      loadDashboardData()
      loadRecentBills()
      loadReminders()
    }

    const goToBills = (status) => {
      uni.navigateTo({
        url: `/pages/bill/list?status=${status || ''}`
      })
    }

    const goToBillDetail = (id) => {
      uni.navigateTo({
        url: `/pages/bill/detail?id=${id}`
      })
    }

    const goToAddProperty = () => {
      uni.navigateTo({ url: '/pages/property/add' })
    }

    const goToAddTenant = () => {
      uni.navigateTo({ url: '/pages/tenant/add' })
    }

    const goToGenerateBills = () => {
      uni.showModal({
        title: '生成账单',
        content: '是否为所有有效合同生成本月账单？',
        success: async (res) => {
          if (res.confirm) {
            try {
              const now = new Date()
              const period = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`
              await api.generateBills({ period })
              uni.showToast({ title: '生成成功', icon: 'success' })
              refresh()
            } catch (e) {
              uni.showToast({ title: '生成失败', icon: 'none' })
            }
          }
        }
      })
    }

    const goToBatchReminder = () => {
      uni.navigateTo({ url: '/pages/reminder/send' })
    }

    const sendReminder = (reminder) => {
      uni.showActionSheet({
        itemList: ['发送短信', '发送微信', '打电话'],
        success: async (res) => {
          if (res.tapIndex === 0) {
            try {
              await api.sendReminders({
                reminder_ids: [reminder.id],
                channel: 'sms'
              })
              uni.showToast({ title: '短信已发送', icon: 'success' })
              refresh()
            } catch (e) {
              uni.showToast({ title: '发送失败', icon: 'none' })
            }
          } else if (res.tapIndex === 1) {
            try {
              await api.sendReminders({
                reminder_ids: [reminder.id],
                channel: 'wechat'
              })
              uni.showToast({ title: '微信已发送', icon: 'success' })
              refresh()
            } catch (e) {
              uni.showToast({ title: '发送失败', icon: 'none' })
            }
          } else if (res.tapIndex === 2) {
            if (reminder.phone) {
              uni.makePhoneCall({ phoneNumber: reminder.phone })
            }
          }
        }
      })
    }

    const setCurrentDate = () => {
      const now = new Date()
      const days = ['日', '一', '二', '三', '四', '五', '六']
      currentDate.value = `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日 星期${days[now.getDay()]}`
    }

    onMounted(() => {
      setCurrentDate()
      refresh()
    })

    return {
      currentDate,
      stats,
      recentBills,
      upcomingReminders,
      formatMoney,
      formatDate,
      getStatusText,
      getStatusClass,
      goToBills,
      goToBillDetail,
      goToAddProperty,
      goToAddTenant,
      goToGenerateBills,
      goToBatchReminder,
      sendReminder,
      refresh
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 40rpx;
  min-height: 100vh;
}

.header-card {
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  padding: 40rpx 30rpx 60rpx;
  color: #fff;

  .header-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 40rpx;
  }

  .greeting {
    font-size: 40rpx;
    font-weight: bold;
  }

  .date {
    font-size: 26rpx;
    opacity: 0.9;
  }

  .stats-grid {
    display: flex;
    justify-content: space-between;
    background: rgba(255, 255, 255, 0.15);
    border-radius: 20rpx;
    padding: 30rpx 20rpx;
  }

  .stat-item {
    flex: 1;
    text-align: center;
    border-right: 1rpx solid rgba(255, 255, 255, 0.2);
    
    &:last-child {
      border-right: none;
    }
  }

  .stat-value {
    display: block;
    font-size: 36rpx;
    font-weight: bold;
    margin-bottom: 8rpx;
    color: #fff !important;
  }

  .stat-label {
    font-size: 24rpx;
    opacity: 0.9;
  }
}

.quick-actions {
  margin-top: -30rpx;
  margin-left: 20rpx;
  margin-right: 20rpx;
  position: relative;
  z-index: 10;

  .action-title {
    font-size: 32rpx;
    font-weight: bold;
    margin-bottom: 30rpx;
    color: #333;
  }

  .action-grid {
    display: flex;
    justify-content: space-around;
  }

  .action-item {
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
    font-size: 40rpx;
    margin-bottom: 15rpx;
    
    &.icon-property { background: #e3f2fd; }
    &.icon-tenant { background: #e8f5e9; }
    &.icon-bill { background: #fff3e0; }
    &.icon-reminder { background: #ffebee; }
  }

  .action-text {
    font-size: 26rpx;
    color: #666;
  }
}

.section {
  margin: 20rpx;

  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 30rpx;
  }

  .section-title {
    font-size: 34rpx;
    font-weight: bold;
    color: #333;
  }

  .section-more {
    display: flex;
    align-items: center;
  }

  .arrow {
    margin-left: 5rpx;
    font-size: 32rpx;
    color: #999;
  }

  .badge {
    background: #e53935;
    color: #fff;
    font-size: 24rpx;
    padding: 4rpx 16rpx;
    border-radius: 20rpx;
    min-width: 40rpx;
    text-align: center;
    
    &.badge-warning {
      background: #fb8c00;
    }
  }
}

.bill-stats {
  display: flex;
  justify-content: space-around;
  padding: 20rpx 0;
  margin-bottom: 20rpx;
  border-bottom: 1rpx solid #f0f0f0;

  .bill-stat {
    text-align: center;
  }

  .bill-stat-value {
    display: block;
    font-size: 36rpx;
    font-weight: bold;
    margin-bottom: 8rpx;
  }

  .bill-stat-label {
    font-size: 24rpx;
    color: #999;
  }
}

.bill-list {
  .bill-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .bill-info {
    flex: 1;
  }

  .bill-tenant {
    display: block;
    font-size: 30rpx;
    font-weight: 500;
    color: #333;
    margin-bottom: 6rpx;
  }

  .bill-address {
    display: block;
    margin-bottom: 4rpx;
  }

  .bill-amount {
    text-align: right;
  }

  .amount {
    display: block;
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 8rpx;
  }
}

.reminder-list {
  .reminder-item {
    display: flex;
    align-items: center;
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .reminder-icon {
    width: 80rpx;
    height: 80rpx;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 36rpx;
    margin-right: 20rpx;
    
    &.overdue_reminder { background: #ffebee; }
    &.contract_expiry { background: #fff3e0; }
    &.rent_reminder { background: #e3f2fd; }
  }

  .reminder-content {
    flex: 1;
  }

  .reminder-title {
    display: block;
    font-size: 30rpx;
    font-weight: 500;
    color: #333;
    margin-bottom: 6rpx;
  }

  .reminder-desc {
    display: block;
    margin-bottom: 4rpx;
    line-height: 1.4;
  }

  .reminder-action {
    padding: 10rpx 20rpx;
    border: 1rpx solid #e53935;
    border-radius: 30rpx;
  }
}

.contract-tip {
  background: #fff3e0;
  padding: 20rpx;
  border-radius: 12rpx;

  .tip-text {
    color: #ef6c00;
    font-size: 28rpx;
    line-height: 1.5;
  }
}

.empty-state {
  padding: 60rpx 0;
  text-align: center;

  .empty-text {
    color: #999;
    font-size: 28rpx;
  }
}

.text-danger { color: #e53935; }
.text-success { color: #43a047; }
.text-primary { color: #1976d2; }
.text-warning { color: #fb8c00; }
.text-muted { color: #999; }
.text-sm { font-size: 26rpx; }
.text-xs { font-size: 22rpx; }

.tag {
  font-size: 22rpx;
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
  
  &.status-unpaid { background: #ffebee; color: #e53935; }
  &.status-paid { background: #e8f5e9; color: #43a047; }
  &.status-partial { background: #fff3e0; color: #fb8c00; }
  &.status-overdue { background: #ffebee; color: #c62828; }
}

.card {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}
</style>
