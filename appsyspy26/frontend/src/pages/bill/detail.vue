<template>
  <view class="page" v-if="bill">
    <view class="status-card" :class="bill.status">
      <text class="status-icon">{{ getStatusIcon(bill.status) }}</text>
      <text class="status-text">{{ getStatusText(bill.status) }}</text>
      <text class="status-amount">¥{{ formatMoney(bill.total_amount) }}</text>
    </view>

    <view class="section-card card">
      <view class="section-header">
        <text class="section-title">基本信息</text>
      </view>
      <view class="info-list">
        <view class="info-row">
          <text class="info-label">租客</text>
          <text class="info-value">{{ bill.tenant_name }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">房源</text>
          <text class="info-value">{{ bill.property_address }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">账期</text>
          <text class="info-value">{{ formatDate(bill.period_start) }} ~ {{ formatDate(bill.period_end) }}</text>
        </view>
        <view class="info-row">
          <text class="info-label">收款日</text>
          <text class="info-value" :class="getDueClass(bill)">{{ formatDate(bill.due_date) }}</text>
        </view>
        <view class="info-row" v-if="bill.created_at">
          <text class="info-label">生成时间</text>
          <text class="info-value">{{ formatDate(bill.created_at) }}</text>
        </view>
      </view>
    </view>

    <view class="section-card card">
      <view class="section-header">
        <text class="section-title">费用明细</text>
      </view>
      <view class="fee-list">
        <view class="fee-row" v-if="bill.rent_amount > 0">
          <text class="fee-name">租金</text>
          <text class="fee-amount">¥{{ formatMoney(bill.rent_amount) }}</text>
        </view>
        <view class="fee-row" v-if="bill.property_fee > 0">
          <text class="fee-name">物业费</text>
          <text class="fee-amount">¥{{ formatMoney(bill.property_fee) }}</text>
        </view>
        <view class="fee-row" v-if="bill.water_fee > 0">
          <text class="fee-name">水费</text>
          <text class="fee-amount">¥{{ formatMoney(bill.water_fee) }}</text>
        </view>
        <view class="fee-row" v-if="bill.electricity_fee > 0">
          <text class="fee-name">电费</text>
          <text class="fee-amount">¥{{ formatMoney(bill.electricity_fee) }}</text>
        </view>
        <view class="fee-row" v-if="bill.gas_fee > 0">
          <text class="fee-name">燃气费</text>
          <text class="fee-amount">¥{{ formatMoney(bill.gas_fee) }}</text>
        </view>
        <view class="fee-row" v-if="bill.internet_fee > 0">
          <text class="fee-name">网费</text>
          <text class="fee-amount">¥{{ formatMoney(bill.internet_fee) }}</text>
        </view>
        <view class="fee-row" v-if="bill.other_fees && bill.other_fees.length > 0" v-for="(fee, idx) in bill.other_fees" :key="idx">
          <text class="fee-name">{{ fee.name }}</text>
          <text class="fee-amount">¥{{ formatMoney(fee.amount) }}</text>
        </view>
        <view class="fee-row total">
          <text class="fee-name">合计</text>
          <text class="fee-amount">¥{{ formatMoney(bill.total_amount) }}</text>
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="bill.payments && bill.payments.length > 0">
      <view class="section-header">
        <text class="section-title">收款记录</text>
      </view>
      <view class="payment-list">
        <view class="payment-item" v-for="payment in bill.payments" :key="payment.id">
          <view class="payment-info">
            <text class="payment-amount">+¥{{ formatMoney(payment.amount) }}</text>
            <text class="payment-method">{{ getPaymentMethodText(payment.payment_method) }}</text>
          </view>
          <text class="payment-date">{{ formatDate(payment.payment_date) }}</text>
        </view>
      </view>
      <view class="payment-summary" v-if="bill.paid_amount > 0">
        <text class="summary-text">已收：<text class="text-success">¥{{ formatMoney(bill.paid_amount) }}</text></text>
        <text class="summary-text" v-if="bill.status !== 'paid'">待收：<text class="text-danger">¥{{ formatMoney(bill.total_amount - bill.paid_amount) }}</text></text>
      </view>
    </view>

    <view class="section-card card" v-if="bill.notes">
      <view class="section-header">
        <text class="section-title">备注</text>
      </view>
      <text class="section-content">{{ bill.notes }}</text>
    </view>

    <view class="bottom-actions">
      <button class="btn btn-secondary" @click="sendReminder" v-if="bill.status !== 'paid'">
        发送催缴
      </button>
      <button class="btn btn-primary" @click="recordPayment" v-if="bill.status !== 'paid'">
        登记收款
      </button>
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
    const bill = ref(null)
    const billId = ref(null)

    const loadBill = async () => {
      if (!billId.value) return
      try {
        const res = await api.getBillDetail(billId.value)
        bill.value = res
      } catch (e) {
        console.error('加载账单详情失败', e)
      }
    }

    const getStatusIcon = (status) => {
      const map = {
        paid: '✅',
        unpaid: '⏳',
        partial: '💵',
        overdue: '⚠️'
      }
      return map[status] || '📄'
    }

    const getPaymentMethodText = (method) => {
      const map = {
        wechat: '微信',
        alipay: '支付宝',
        bank: '银行卡',
        cash: '现金'
      }
      return map[method] || method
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

    const recordPayment = () => {
      uni.showActionSheet({
        itemList: ['微信', '支付宝', '银行卡', '现金'],
        success: async (res) => {
          const methods = ['wechat', 'alipay', 'bank', 'cash']
          const method = methods[res.tapIndex]
          
          uni.showModal({
            title: '登记收款',
            editable: true,
            placeholderText: `请输入收款金额（应收${bill.value.total_amount}元）`,
            success: async (modalRes) => {
              if (modalRes.confirm) {
                const amount = parseFloat(modalRes.content)
                if (!amount || amount <= 0) {
                  uni.showToast({ title: '请输入有效金额', icon: 'none' })
                  return
                }
                try {
                  await api.createPayment({
                    bill_id: bill.value.id,
                    amount: amount,
                    payment_method: method,
                    notes: ''
                  })
                  uni.showToast({ title: '登记成功', icon: 'success' })
                  loadBill()
                } catch (e) {
                  uni.showToast({ title: '登记失败', icon: 'none' })
                }
              }
            }
          })
        }
      })
    }

    const sendReminder = () => {
      uni.showActionSheet({
        itemList: ['发送催缴短信', '发送微信', '打电话'],
        success: async (res) => {
          if (res.tapIndex === 0) {
            try {
              await api.sendReminders({
                bill_ids: [bill.value.id],
                channel: 'sms',
                template_type: 'formal'
              })
              uni.showToast({ title: '短信已发送', icon: 'success' })
            } catch (e) {
              uni.showToast({ title: '发送失败', icon: 'none' })
            }
          } else if (res.tapIndex === 1) {
            uni.showToast({ title: '微信已发送', icon: 'success' })
          } else if (res.tapIndex === 2 && bill.value.tenant_phone) {
            uni.makePhoneCall({ phoneNumber: bill.value.tenant_phone })
          }
        }
      })
    }

    onShow(() => {
      loadBill()
    })

    onMounted(() => {
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      billId.value = currentPage.options.id
      loadBill()
    })

    return {
      bill,
      loadBill,
      formatMoney,
      formatDate,
      getStatusText,
      getStatusIcon,
      getPaymentMethodText,
      getDueDays,
      getDueClass,
      recordPayment,
      sendReminder
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 140rpx;
  min-height: 100vh;
}

.status-card {
  padding: 50rpx 30rpx;
  text-align: center;
  color: #fff;

  &.paid { background: linear-gradient(135deg, #43a047 0%, #2e7d32 100%); }
  &.unpaid { background: linear-gradient(135deg, #fb8c00 0%, #ef6c00 100%); }
  &.partial { background: linear-gradient(135deg, #1e88e5 0%, #1565c0 100%); }
  &.overdue { background: linear-gradient(135deg, #e53935 0%, #c62828 100%); }

  .status-icon {
    font-size: 80rpx;
    display: block;
    margin-bottom: 15rpx;
  }

  .status-text {
    font-size: 32rpx;
    display: block;
    margin-bottom: 10rpx;
    opacity: 0.95;
  }

  .status-amount {
    font-size: 56rpx;
    font-weight: bold;
  }
}

.section-card {
  margin: 20rpx;

  .section-header {
    margin-bottom: 20rpx;
  }

  .section-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
  }

  .section-content {
    font-size: 28rpx;
    color: #666;
    line-height: 1.6;
  }
}

.info-list,
.fee-list {
  .info-row,
  .fee-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }

    &.total {
      border-top: 2rpx solid #f0f0f0;
      border-bottom: none;
      padding-top: 20rpx;
      margin-top: 5rpx;
    }
  }

  .info-label,
  .fee-name {
    font-size: 28rpx;
    color: #666;
  }

  .info-value {
    font-size: 28rpx;
    color: #333;
    text-align: right;
    max-width: 60%;
  }

  .fee-amount {
    font-size: 28rpx;
    color: #333;
    font-weight: 500;
  }

  .total .fee-name,
  .total .fee-amount {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
  }

  .total .fee-amount {
    color: #e53935;
  }
}

.payment-list {
  .payment-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 15rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .payment-info {
    display: flex;
    align-items: center;
    gap: 15rpx;
  }

  .payment-amount {
    font-size: 30rpx;
    font-weight: bold;
    color: #43a047;
  }

  .payment-method {
    font-size: 24rpx;
    padding: 4rpx 12rpx;
    background: #f5f5f5;
    border-radius: 8rpx;
    color: #666;
  }

  .payment-date {
    font-size: 24rpx;
    color: #999;
  }
}

.payment-summary {
  display: flex;
  justify-content: space-around;
  margin-top: 20rpx;
  padding-top: 20rpx;
  border-top: 1rpx dashed #f0f0f0;

  .summary-text {
    font-size: 26rpx;
    color: #666;
  }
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

.btn-primary {
  background: #e53935;
  color: #fff;
}
</style>
