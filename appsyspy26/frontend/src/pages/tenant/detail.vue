<template>
  <view class="page" v-if="tenant">
    <view class="header-card">
      <view class="tenant-avatar">
        {{ tenant.name.charAt(0) }}
      </view>
      <view class="tenant-basic">
        <text class="tenant-name">{{ tenant.name }}</text>
        <view class="contact-row">
          <text class="tenant-phone" @click="callTenant(tenant.phone)">📞 {{ tenant.phone }}</text>
        </view>
        <text class="tenant-id" v-if="tenant.id_card">身份证：{{ tenant.id_card }}</text>
      </view>
    </view>

    <view class="section-card card" v-if="tenant.active_contract">
      <view class="section-header">
        <text class="section-title">当前合同</text>
        <text class="contract-status active">在租</text>
      </view>
      
      <view class="contract-info">
        <view class="info-row">
          <text class="info-label">房源地址</text>
          <text class="info-value">{{ tenant.active_contract.property_address }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">租期</text>
          <text class="info-value">{{ formatDate(tenant.active_contract.start_date) }} ~ {{ formatDate(tenant.active_contract.end_date) }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">剩余时间</text>
          <text class="info-value" :class="getDaysRemainingClass(tenant.active_contract)">
            {{ getDaysRemaining(tenant.active_contract) }}
          </text>
        </view>
        <view class="info-row">
          <text class="info-label">月租金</text>
          <text class="info-value highlight">¥{{ formatMoney(tenant.active_contract.rent_amount) }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">押金</text>
          <text class="info-value">¥{{ formatMoney(tenant.active_contract.deposit) }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">付款方式</text>
          <text class="info-value">{{ formatCycle(tenant.active_contract.payment_cycle) }}</text>
        </view>
        <view class="info-row" v-if="tenant.active_contract.additional_fees && tenant.active_contract.additional_fees.length > 0">
          <text class="info-label">附加费用</text>
          <view class="fee-tags">
            <text class="fee-tag" v-for="(fee, idx) in tenant.active_contract.additional_fees" :key="idx">
              {{ fee.name }} ¥{{ formatMoney(fee.amount) }}
            </text>
          </view>
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="tenant.emergency_contact">
      <view class="section-header">
        <text class="section-title">紧急联系人</text>
      </view>
      <view class="info-row">
        <text class="info-label">姓名</text>
        <text class="info-value">{{ tenant.emergency_contact }}</text>
      </view>
      <view class="info-row" v-if="tenant.emergency_phone">
        <text class="info-label">电话</text>
        <text class="info-value" @click="callTenant(tenant.emergency_phone)">{{ tenant.emergency_phone }}</text>
      </view>
    </view>

    <view class="section-card card" v-if="tenant.bills && tenant.bills.length > 0">
      <view class="section-header">
        <text class="section-title">账单记录</text>
        <view class="section-more" @click="goToBills">
          <text class="text-sm text-muted">查看全部</text>
          <text class="arrow">›</text>
        </view>
      </view>
      
      <view class="bill-summary">
        <view class="summary-item">
          <text class="summary-value text-warning">{{ tenant.bills.filter(b => b.status === 'unpaid' || b.status === 'partial').length }}</text>
          <text class="summary-label">待收笔数</text>
        </view>
        <view class="summary-item">
          <text class="summary-value text-danger">¥{{ formatMoney(tenant.total_unpaid) }}</text>
          <text class="summary-label">待收金额</text>
        </view>
      </view>

      <view class="bill-list">
        <view 
          class="bill-item" 
          v-for="bill in tenant.bills.slice(0, 3)" 
          :key="bill.id"
          @click="goToBillDetail(bill.id)"
        >
          <view class="bill-period">{{ formatDate(bill.period_start) }} ~ {{ formatDate(bill.period_end) }}</view>
          <view class="bill-info">
            <text class="bill-amount">¥{{ formatMoney(bill.total_amount) }}</text>
            <text class="bill-tag" :class="bill.status">{{ getStatusText(bill.status) }}</text>
          </view>
        </view>
      </view>
    </view>

    <view class="section-card card">
      <view class="section-header">
        <text class="section-title">快捷操作</text>
      </view>
      <view class="action-grid">
        <view class="action-item" @click="sendReminder">
          <text class="action-icon">📢</text>
          <text class="action-text">发送催缴</text>
        </view>
        <view class="action-item" @click="recordPayment">
          <text class="action-icon">💰</text>
          <text class="action-text">登记收款</text>
        </view>
        <view class="action-item" @click="addMaintenance">
          <text class="action-icon">🔧</text>
          <text class="action-text">维修记录</text>
        </view>
        <view class="action-item" @click="addNote">
          <text class="action-icon">📝</text>
          <text class="action-text">添加备忘</text>
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="tenant.notes">
      <view class="section-header">
        <text class="section-title">备注信息</text>
      </view>
      <text class="section-content">{{ tenant.notes }}</text>
    </view>

    <view class="bottom-actions">
      <button class="btn btn-secondary" @click="editTenant">编辑信息</button>
      <button class="btn btn-danger" @click="terminateContract" v-if="tenant.active_contract">终止合同</button>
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
    const tenant = ref(null)
    const tenantId = ref(null)

    const loadTenant = async () => {
      if (!tenantId.value) return
      try {
        const res = await api.getTenantDetail(tenantId.value)
        tenant.value = res
      } catch (e) {
        console.error('加载租客详情失败', e)
      }
    }

    const formatCycle = (cycle) => {
      const map = {
        monthly: '月付',
        quarterly: '季付',
        half_yearly: '半年付',
        yearly: '年付'
      }
      return map[cycle] || cycle
    }

    const getDaysRemaining = (contract) => {
      const end = new Date(contract.end_date)
      const now = new Date()
      const diff = Math.ceil((end - now) / (1000 * 60 * 60 * 24))
      if (diff < 0) return `已逾期${Math.abs(diff)}天`
      if (diff === 0) return '今日到期'
      return `剩余${diff}天`
    }

    const getDaysRemainingClass = (contract) => {
      const end = new Date(contract.end_date)
      const now = new Date()
      const diff = Math.ceil((end - now) / (1000 * 60 * 60 * 24))
      if (diff < 0) return 'text-danger'
      if (diff <= 30) return 'text-warning'
      return 'text-success'
    }

    const callTenant = (phone) => {
      if (phone) {
        uni.makePhoneCall({ phoneNumber: phone })
      }
    }

    const sendReminder = () => {
      uni.showActionSheet({
        itemList: ['发送催缴短信', '发送微信', '打电话'],
        success: async (res) => {
          if (res.tapIndex === 0 || res.tapIndex === 1) {
            uni.showToast({ title: '已发送', icon: 'success' })
          } else if (res.tapIndex === 2) {
            callTenant(tenant.value.phone)
          }
        }
      })
    }

    const recordPayment = () => {
      uni.showToast({ title: '功能开发中', icon: 'none' })
    }

    const addMaintenance = () => {
      uni.navigateTo({ url: `/pages/maintenance/add?tenant_id=${tenantId.value}` })
    }

    const addNote = () => {
      uni.showToast({ title: '功能开发中', icon: 'none' })
    }

    const goToBills = () => {
      uni.navigateTo({ url: `/pages/bill/list?tenant_id=${tenantId.value}` })
    }

    const goToBillDetail = (id) => {
      uni.navigateTo({ url: `/pages/bill/detail?id=${id}` })
    }

    const editTenant = () => {
      uni.showToast({ title: '功能开发中', icon: 'none' })
    }

    const terminateContract = () => {
      uni.showModal({
        title: '确认终止',
        content: '确定要终止该合同吗？',
        confirmColor: '#e53935',
        success: async (res) => {
          if (res.confirm) {
            try {
              await api.terminateContract(tenant.value.active_contract.id)
              uni.showToast({ title: '已终止', icon: 'success' })
              loadTenant()
            } catch (e) {
              uni.showToast({ title: '操作失败', icon: 'none' })
            }
          }
        }
      })
    }

    onShow(() => {
      loadTenant()
    })

    onMounted(() => {
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      tenantId.value = currentPage.options.id
      loadTenant()
    })

    return {
      tenant,
      loadTenant,
      formatMoney,
      formatDate,
      formatCycle,
      getStatusText,
      getDaysRemaining,
      getDaysRemainingClass,
      callTenant,
      sendReminder,
      recordPayment,
      addMaintenance,
      addNote,
      goToBills,
      goToBillDetail,
      editTenant,
      terminateContract
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 140rpx;
  min-height: 100vh;
}

.header-card {
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  padding: 40rpx 30rpx;
  display: flex;
  align-items: center;
  gap: 30rpx;
  color: #fff;
}

.tenant-avatar {
  width: 140rpx;
  height: 140rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.3);
  color: #fff;
  font-size: 60rpx;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
  border: 4rpx solid rgba(255, 255, 255, 0.5);
}

.tenant-basic {
  flex: 1;
}

.tenant-name {
  display: block;
  font-size: 40rpx;
  font-weight: bold;
  margin-bottom: 10rpx;
}

.contact-row {
  margin-bottom: 8rpx;
}

.tenant-phone {
  font-size: 30rpx;
  opacity: 0.95;
}

.tenant-id {
  font-size: 26rpx;
  opacity: 0.85;
}

.section-card {
  margin: 20rpx;

  .section-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20rpx;
  }

  .section-title {
    font-size: 32rpx;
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

  .section-content {
    font-size: 28rpx;
    color: #666;
    line-height: 1.6;
  }

  .contract-status {
    padding: 6rpx 16rpx;
    border-radius: 20rpx;
    font-size: 24rpx;
    
    &.active {
      background: #e8f5e9;
      color: #43a047;
    }
  }
}

.contract-info {
  .info-row {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    padding: 15rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .info-label {
    font-size: 28rpx;
    color: #999;
    flex-shrink: 0;
    width: 160rpx;
  }

  .info-value {
    font-size: 28rpx;
    color: #333;
    text-align: right;
    flex: 1;
    
    &.highlight {
      color: #e53935;
      font-weight: bold;
      font-size: 32rpx;
    }
  }

  .fee-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 10rpx;
    justify-content: flex-end;
  }

  .fee-tag {
    font-size: 24rpx;
    padding: 4rpx 12rpx;
    background: #f5f5f5;
    border-radius: 8rpx;
    color: #666;
  }
}

.bill-summary {
  display: flex;
  padding: 20rpx 0;
  margin-bottom: 15rpx;
  border-bottom: 1rpx solid #f0f0f0;

  .summary-item {
    flex: 1;
    text-align: center;
  }

  .summary-value {
    display: block;
    font-size: 36rpx;
    font-weight: bold;
    margin-bottom: 5rpx;
  }

  .summary-label {
    font-size: 24rpx;
    color: #999;
  }
}

.bill-list {
  .bill-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .bill-period {
    font-size: 26rpx;
    color: #666;
  }

  .bill-info {
    display: flex;
    align-items: center;
    gap: 15rpx;
  }

  .bill-amount {
    font-size: 30rpx;
    font-weight: bold;
    color: #333;
  }

  .bill-tag {
    padding: 4rpx 12rpx;
    border-radius: 12rpx;
    font-size: 22rpx;
    
    &.paid { background: #e8f5e9; color: #43a047; }
    &.unpaid { background: #ffebee; color: #e53935; }
    &.partial { background: #fff3e0; color: #fb8c00; }
    &.overdue { background: #ffebee; color: #c62828; }
  }
}

.action-grid {
  display: flex;
  justify-content: space-around;
}

.action-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20rpx;
}

.action-icon {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 44rpx;
  margin-bottom: 15rpx;
  background: #f5f5f5;
}

.action-text {
  font-size: 26rpx;
  color: #666;
}

.bottom-actions {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fff;
  padding: 20rpx 30rpx;
  padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  display: flex;
  gap: 20rpx;
  box-shadow: 0 -2rpx 10rpx rgba(0, 0, 0, 0.05);
  z-index: 100;
}

.btn {
  flex: 1;
  height: 90rpx;
  line-height: 90rpx;
  font-size: 30rpx;
  font-weight: bold;
  border-radius: 45rpx;
  border: none;
}

.btn-secondary {
  background: #f5f5f5;
  color: #666;
}

.btn-danger {
  background: #e53935;
  color: #fff;
}
</style>
