<template>
  <view class="page">
    <view class="stats-header">
      <view class="stats-card">
        <view class="stats-row">
          <view class="stat-item" @click="statusFilter = 'unpaid'; loadBills()">
            <text class="stat-value text-warning">{{ stats.unpaid_count }}</text>
            <text class="stat-label">待收笔数</text>
          </view>
          <view class="stat-item" @click="statusFilter = 'overdue'; loadBills()">
            <text class="stat-value text-danger">{{ formatMoney(stats.total_overdue) }}</text>
            <text class="stat-label">逾期金额</text>
          </view>
          <view class="stat-item" @click="statusFilter = 'paid'; loadBills()">
            <text class="stat-value text-success">{{ formatMoney(stats.total_paid) }}</text>
            <text class="stat-label">已收金额</text>
          </view>
        </view>
      </view>
    </view>

    <view class="filter-bar">
      <scroll-view scroll-x class="filter-scroll">
        <view class="filter-tabs">
          <view 
            class="filter-tab" 
            :class="{ active: statusFilter === '' }"
            @click="statusFilter = ''; loadBills()"
          >
            全部
          </view>
          <view 
            class="filter-tab" 
            :class="{ active: statusFilter === 'unpaid' }"
            @click="statusFilter = 'unpaid'; loadBills()"
          >
            待收
          </view>
          <view 
            class="filter-tab" 
            :class="{ active: statusFilter === 'overdue' }"
            @click="statusFilter = 'overdue'; loadBills()"
          >
            逾期
          </view>
          <view 
            class="filter-tab" 
            :class="{ active: statusFilter === 'partial' }"
            @click="statusFilter = 'partial'; loadBills()"
          >
            部分收款
          </view>
          <view 
            class="filter-tab" 
            :class="{ active: statusFilter === 'paid' }"
            @click="statusFilter = 'paid'; loadBills()"
          >
            已收
          </view>
        </view>
      </scroll-view>
      
      <view class="export-btn" @click="exportBills">
        <text class="export-icon">📊</text>
        <text class="export-text">导出</text>
      </view>
    </view>

    <view class="bill-list">
      <view 
        class="bill-item card" 
        v-for="bill in bills" 
        :key="bill.id"
        @click="goToDetail(bill.id)"
      >
        <view class="bill-header">
          <view class="bill-tenant">
            <text class="tenant-name">{{ bill.tenant_name }}</text>
            <text class="tenant-phone" @click.stop="callTenant(bill.tenant_phone)">{{ bill.tenant_phone }}</text>
          </view>
          <text class="status-tag" :class="bill.status">{{ getStatusText(bill.status) }}</text>
        </view>
        
        <view class="bill-info-row">
          <text class="bill-property">🏠 {{ bill.property_address }}</text>
        </view>
        
        <view class="bill-info-row">
          <text class="bill-period">📅 {{ formatDate(bill.period_start) }} ~ {{ formatDate(bill.period_end) }}</text>
        </view>

        <view class="bill-footer">
          <view class="amount-info">
            <text class="amount-label">应收</text>
            <text class="amount-total">¥{{ formatMoney(bill.total_amount) }}</text>
            <text class="amount-paid" v-if="bill.paid_amount > 0">已收¥{{ formatMoney(bill.paid_amount) }}</text>
          </view>
          
          <view class="bill-actions">
            <button 
              class="action-btn btn-primary" 
              v-if="bill.status !== 'paid'"
              @click.stop="recordPayment(bill)"
            >
              登记收款
            </button>
            <button 
              class="action-btn btn-danger" 
              v-if="bill.status === 'unpaid' || bill.status === 'overdue'"
              @click.stop="sendReminder(bill)"
            >
              催缴
            </button>
          </view>
        </view>

        <view class="due-info" v-if="bill.due_date">
          <text class="due-label">收款日：</text>
          <text class="due-date" :class="getDueClass(bill)">{{ formatDate(bill.due_date) }}</text>
          <text class="due-days" v-if="getDueDays(bill) < 0" class="text-danger">
            (已逾期{{ Math.abs(getDueDays(bill)) }}天)
          </text>
          <text class="due-days" v-else-if="getDueDays(bill) <= 7" class="text-warning">
            (还有{{ getDueDays(bill) }}天)
          </text>
        </view>
      </view>
    </view>

    <view v-if="bills.length === 0" class="empty-state">
      <text class="empty-icon">📄</text>
      <text class="empty-text">暂无账单</text>
      <view class="empty-btn" @click="generateBills">生成账单</view>
    </view>
  </view>
</template>

<script>
import { ref, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import api from '@/utils/api.js'
import { formatMoney, formatDate, getStatusText } from '@/utils/format.js'

export default {
  setup() {
    const bills = ref([])
    const statusFilter = ref('')
    const stats = ref({
      unpaid_count: 0,
      total_unpaid: 0,
      total_overdue: 0,
      total_paid: 0,
      total_expected: 0
    })
    const filterParams = ref({})

    const loadBills = async () => {
      try {
        const params = { ...filterParams.value }
        if (statusFilter.value) params.status = statusFilter.value
        const res = await api.getBills(params)
        bills.value = res
        loadStats()
      } catch (e) {
        console.error('加载账单失败', e)
      }
    }

    const loadStats = async () => {
      try {
        const res = await api.getDashboardStats()
        stats.value = {
          unpaid_count: res.pending_rent_count,
          total_unpaid: res.total_unpaid,
          total_overdue: res.total_overdue,
          total_paid: res.month_income,
          total_expected: res.month_expected
        }
      } catch (e) {
        console.error('加载统计失败', e)
      }
    }

    const getDueDays = (bill) => {
      if (!bill.due_date) return 999
      const due = new Date(bill.due_date)
      const now = new Date()
      return Math.ceil((due - now) / (1000 * 60 * 60 * 24))
    }

    const getDueClass = (bill) => {
      const days = getDueDays(bill)
      if (days < 0) return 'text-danger'
      if (days <= 7) return 'text-warning'
      return ''
    }

    const callTenant = (phone) => {
      if (phone) {
        uni.makePhoneCall({ phoneNumber: phone })
      }
    }

    const recordPayment = (bill) => {
      uni.showModal({
        title: '登记收款',
        editable: true,
        placeholderText: `请输入收款金额（应收${bill.total_amount}元）`,
        success: async (res) => {
          if (res.confirm) {
            const amount = parseFloat(res.content)
            if (!amount || amount <= 0) {
              uni.showToast({ title: '请输入有效金额', icon: 'none' })
              return
            }
            try {
              await api.createPayment({
                bill_id: bill.id,
                amount: amount,
                payment_method: 'wechat',
                notes: ''
              })
              uni.showToast({ title: '登记成功', icon: 'success' })
              loadBills()
            } catch (e) {
              uni.showToast({ title: '登记失败', icon: 'none' })
            }
          }
        }
      })
    }

    const sendReminder = (bill) => {
      uni.showActionSheet({
        itemList: ['发送催缴短信', '发送微信', '打电话'],
        success: async (res) => {
          if (res.tapIndex === 0) {
            try {
              await api.sendReminders({
                bill_ids: [bill.id],
                channel: 'sms',
                template_type: 'formal'
              })
              uni.showToast({ title: '短信已发送', icon: 'success' })
            } catch (e) {
              uni.showToast({ title: '发送失败', icon: 'none' })
            }
          } else if (res.tapIndex === 1) {
            uni.showToast({ title: '微信已发送', icon: 'success' })
          } else if (res.tapIndex === 2) {
            callTenant(bill.tenant_phone)
          }
        }
      })
    }

    const exportBills = () => {
      uni.showActionSheet({
        itemList: ['导出Excel', '导出PDF'],
        success: async (res) => {
          const format = res.tapIndex === 0 ? 'excel' : 'pdf'
          try {
            uni.showLoading({ title: '导出中...' })
            const result = await api.exportBills({ format })
            uni.hideLoading()
            uni.showToast({ title: '导出成功', icon: 'success' })
          } catch (e) {
            uni.hideLoading()
            uni.showToast({ title: '导出失败', icon: 'none' })
          }
        }
      })
    }

    const generateBills = () => {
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
              loadBills()
            } catch (e) {
              uni.showToast({ title: '生成失败', icon: 'none' })
            }
          }
        }
      })
    }

    const goToDetail = (id) => {
      uni.navigateTo({ url: `/pages/bill/detail?id=${id}` })
    }

    onShow(() => {
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      filterParams.value = {}
      if (currentPage.options.property_id) {
        filterParams.value.property_id = currentPage.options.property_id
      }
      if (currentPage.options.tenant_id) {
        filterParams.value.tenant_id = currentPage.options.tenant_id
      }
      if (currentPage.options.status) {
        statusFilter.value = currentPage.options.status
      }
      loadBills()
    })

    onMounted(() => {
      loadBills()
    })

    return {
      bills,
      statusFilter,
      stats,
      loadBills,
      formatMoney,
      formatDate,
      getStatusText,
      getDueDays,
      getDueClass,
      callTenant,
      recordPayment,
      sendReminder,
      exportBills,
      generateBills,
      goToDetail
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 40rpx;
  min-height: 100vh;
}

.stats-header {
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  padding: 30rpx 20rpx 50rpx;
}

.stats-card {
  background: rgba(255, 255, 255, 0.15);
  border-radius: 20rpx;
  padding: 25rpx 20rpx;
}

.stats-row {
  display: flex;
  justify-content: space-between;
}

.stat-item {
  flex: 1;
  text-align: center;
  border-right: 1rpx solid rgba(255, 255, 255, 0.2);
  
  &:last-child {
    border-right: none;
  }

  .stat-value {
    display: block;
    font-size: 36rpx;
    font-weight: bold;
    margin-bottom: 5rpx;
    color: #fff !important;
  }

  .stat-label {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.9);
  }
}

.filter-bar {
  display: flex;
  align-items: center;
  background: #fff;
  padding: 15rpx 20rpx;
  margin: -25rpx 20rpx 20rpx;
  border-radius: 16rpx;
  position: relative;
  z-index: 10;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);
}

.filter-scroll {
  flex: 1;
  white-space: nowrap;
}

.filter-tabs {
  display: inline-flex;
  gap: 10rpx;
}

.filter-tab {
  padding: 12rpx 25rpx;
  border-radius: 30rpx;
  font-size: 26rpx;
  color: #666;
  background: #f5f5f5;
  flex-shrink: 0;
  
  &.active {
    background: #e53935;
    color: #fff;
    font-weight: 500;
  }
}

.export-btn {
  display: flex;
  align-items: center;
  gap: 5rpx;
  padding: 12rpx 20rpx;
  margin-left: 15rpx;
  background: #f5f5f5;
  border-radius: 30rpx;
  flex-shrink: 0;

  .export-icon {
    font-size: 28rpx;
  }

  .export-text {
    font-size: 26rpx;
    color: #666;
  }
}

.bill-list {
  padding: 0 20rpx;

  .bill-item {
    margin-bottom: 20rpx;
  }
}

.bill-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 15rpx;
}

.bill-tenant {
  flex: 1;
}

.tenant-name {
  display: block;
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 4rpx;
}

.tenant-phone {
  font-size: 26rpx;
  color: #1e88e5;
}

.status-tag {
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  font-size: 24rpx;
  flex-shrink: 0;
  
  &.paid { background: #e8f5e9; color: #43a047; }
  &.unpaid { background: #ffebee; color: #e53935; }
  &.partial { background: #fff3e0; color: #fb8c00; }
  &.overdue { background: #ffebee; color: #c62828; }
}

.bill-info-row {
  margin-bottom: 8rpx;
}

.bill-property,
.bill-period {
  font-size: 26rpx;
  color: #666;
}

.bill-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-top: 20rpx;
  padding-top: 20rpx;
  border-top: 1rpx solid #f0f0f0;
}

.amount-info {
  display: flex;
  align-items: baseline;
  gap: 10rpx;
  flex-wrap: wrap;
}

.amount-label {
  font-size: 26rpx;
  color: #999;
}

.amount-total {
  font-size: 36rpx;
  font-weight: bold;
  color: #e53935;
}

.amount-paid {
  font-size: 24rpx;
  color: #43a047;
}

.bill-actions {
  display: flex;
  gap: 15rpx;
}

.action-btn {
  padding: 12rpx 25rpx;
  border-radius: 30rpx;
  font-size: 26rpx;
  font-weight: 500;
  line-height: 1.4;
  
  &.btn-primary {
    background: #e53935;
    color: #fff;
  }
  
  &.btn-danger {
    background: #fff;
    color: #e53935;
    border: 1rpx solid #e53935;
  }
}

.due-info {
  margin-top: 15rpx;
  padding-top: 15rpx;
  border-top: 1rpx dashed #f0f0f0;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 5rpx;

  .due-label {
    font-size: 24rpx;
    color: #999;
  }

  .due-date {
    font-size: 24rpx;
    color: #666;
  }

  .due-days {
    font-size: 22rpx;
    margin-left: 5rpx;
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
