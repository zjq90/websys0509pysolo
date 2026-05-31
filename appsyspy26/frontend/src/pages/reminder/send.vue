<template>
  <view class="page">
    <view class="header-card">
      <text class="header-title">批量催缴</text>
      <text class="header-subtitle">选择需要催缴的租客，一键发送提醒</text>
    </view>

    <view class="template-section card">
      <view class="section-header">
        <text class="section-title">选择催缴模板</text>
      </view>
      <view class="template-list">
        <view 
          class="template-item" 
          :class="{ active: selectedTemplate === tpl.type }"
          v-for="tpl in templates" 
          :key="tpl.type"
          @click="selectTemplate(tpl.type)"
        >
          <view class="template-header">
            <text class="template-icon">{{ tpl.icon }}</text>
            <text class="template-name">{{ tpl.name }}</text>
          </view>
          <text class="template-preview">{{ tpl.preview }}</text>
        </view>
      </view>
      <view class="custom-template" v-if="selectedTemplate === 'custom'">
        <textarea 
          class="template-textarea" 
          v-model="customContent" 
          placeholder="请输入自定义催缴内容..."
          maxlength="500"
        />
        <text class="char-count">{{ customContent.length }}/500</text>
      </view>
    </view>

    <view class="tenant-section card">
      <view class="section-header">
        <text class="section-title">选择租客</text>
        <view class="select-all">
          <checkbox :checked="isAllSelected" @change="toggleSelectAll" color="#e53935" />
          <text class="select-all-text">{{ isAllSelected ? '取消全选' : '全选' }}</text>
        </view>
      </view>

      <view class="filter-tabs">
        <view 
          class="filter-tab" 
          :class="{ active: filterType === 'all' }"
          @click="filterType = 'all'"
        >
          全部
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: filterType === 'overdue' }"
          @click="filterType = 'overdue'"
        >
          已逾期
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: filterType === 'upcoming' }"
          @click="filterType = 'upcoming'"
        >
          即将到期
        </view>
      </view>

      <view class="tenant-list" v-if="filteredTenants.length > 0">
        <view 
          class="tenant-item" 
          v-for="tenant in filteredTenants" 
          :key="tenant.id"
          @click="toggleTenant(tenant.id)"
        >
          <checkbox :checked="selectedTenants.includes(tenant.id)" color="#e53935" />
          <view class="tenant-info">
            <text class="tenant-name">{{ tenant.tenant_name }}</text>
            <text class="tenant-bill">
              {{ getBillDesc(tenant) }}
            </text>
          </view>
          <view class="tenant-amount">
            <text class="amount" :class="tenant.is_overdue ? 'text-danger' : 'text-warning'">
              ¥{{ formatMoney(tenant.total_amount) }}
            </text>
            <text class="due-info">{{ getDueInfo(tenant) }}</text>
          </view>
        </view>
      </view>

      <view v-else class="empty-state">
        <text class="empty-text">暂无需要催缴的账单</text>
      </view>
    </view>

    <view class="channel-section card">
      <view class="section-header">
        <text class="section-title">发送渠道</text>
      </view>
      <view class="channel-options">
        <view 
          class="channel-option" 
          :class="{ active: channels.sms }"
          @click="channels.sms = !channels.sms"
        >
          <text class="channel-icon">💬</text>
          <text class="channel-name">短信</text>
          <checkbox :checked="channels.sms" color="#e53935" />
        </view>
        <view 
          class="channel-option" 
          :class="{ active: channels.wechat }"
          @click="channels.wechat = !channels.wechat"
        >
          <text class="channel-icon">💚</text>
          <text class="channel-name">微信</text>
          <checkbox :checked="channels.wechat" color="#e53935" />
        </view>
      </view>
    </view>

    <view class="bottom-bar">
      <view class="summary-info">
        <text class="summary-text">已选 <text class="text-primary">{{ selectedTenants.length }}</text> 位租客</text>
        <text class="summary-amount">合计 ¥{{ formatMoney(totalAmount) }}</text>
      </view>
      <button class="send-btn" @click="sendReminders" :disabled="!canSend">
        发送催缴
      </button>
    </view>
  </view>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import api from '@/utils/api.js'
import { formatMoney, formatDate } from '@/utils/format.js'

export default {
  setup() {
    const tenants = ref([])
    const selectedTenants = ref([])
    const selectedTemplate = ref('gentle')
    const customContent = ref('')
    const filterType = ref('all')
    const channels = ref({
      sms: true,
      wechat: false
    })

    const templates = [
      { type: 'gentle', name: '温和提醒', icon: '😊', preview: '您好，本月房租账单已出，请在方便时安排付款，如有任何问题请随时联系我~' },
      { type: 'formal', name: '正式提醒', icon: '📋', preview: '尊敬的租客，您的本期租金账单已到期，请于3日内缴纳，逾期将按合同约定产生滞纳金。' },
      { type: 'humorous', name: '幽默提醒', icon: '😄', preview: '亲~ 又到了交房租的日子啦，钱包准备好了吗？记得按时交租哦，不然我要上门蹭饭啦~' },
      { type: 'custom', name: '自定义', icon: '✏️', preview: '点击此处输入自定义内容' }
    ]

    const loadUnpaidBills = async () => {
      try {
        const res = await api.getBills({ status: 'unpaid' })
        tenants.value = res.map(bill => ({
          id: bill.id,
          tenant_id: bill.tenant_id,
          tenant_name: bill.tenant_name,
          tenant_phone: bill.tenant_phone,
          total_amount: bill.total_amount,
          due_date: bill.due_date,
          is_overdue: bill.status === 'overdue',
          period_start: bill.period_start,
          period_end: bill.period_end,
          property_address: bill.property_address
        }))
      } catch (e) {
        console.error('加载账单失败', e)
      }
    }

    const filteredTenants = computed(() => {
      if (filterType.value === 'overdue') {
        return tenants.value.filter(t => t.is_overdue)
      } else if (filterType.value === 'upcoming') {
        return tenants.value.filter(t => !t.is_overdue)
      }
      return tenants.value
    })

    const isAllSelected = computed(() => {
      return filteredTenants.value.length > 0 && 
             filteredTenants.value.every(t => selectedTenants.value.includes(t.id))
    })

    const totalAmount = computed(() => {
      return selectedTenants.value.reduce((sum, id) => {
        const tenant = tenants.value.find(t => t.id === id)
        return sum + (tenant ? tenant.total_amount : 0)
      }, 0)
    })

    const canSend = computed(() => {
      return selectedTenants.value.length > 0 && 
             (channels.value.sms || channels.value.wechat) &&
             (selectedTemplate.value !== 'custom' || customContent.value.trim())
    })

    const selectTemplate = (type) => {
      selectedTemplate.value = type
    }

    const toggleTenant = (id) => {
      const index = selectedTenants.value.indexOf(id)
      if (index > -1) {
        selectedTenants.value.splice(index, 1)
      } else {
        selectedTenants.value.push(id)
      }
    }

    const toggleSelectAll = () => {
      if (isAllSelected.value) {
        filteredTenants.value.forEach(t => {
          const idx = selectedTenants.value.indexOf(t.id)
          if (idx > -1) selectedTenants.value.splice(idx, 1)
        })
      } else {
        filteredTenants.value.forEach(t => {
          if (!selectedTenants.value.includes(t.id)) {
            selectedTenants.value.push(t.id)
          }
        })
      }
    }

    const getBillDesc = (tenant) => {
      return `${formatDate(tenant.period_start)} ~ ${formatDate(tenant.period_end)} · ${tenant.property_address}`
    }

    const getDueInfo = (tenant) => {
      if (!tenant.due_date) return ''
      const due = new Date(tenant.due_date)
      const now = new Date()
      const diff = Math.ceil((due - now) / (1000 * 60 * 60 * 24))
      if (diff < 0) return `已逾期${Math.abs(diff)}天`
      if (diff === 0) return '今日到期'
      return `${diff}天后到期`
    }

    const sendReminders = async () => {
      if (!canSend.value) return

      uni.showModal({
        title: '确认发送',
        content: `确定要向${selectedTenants.value.length}位租客发送催缴通知吗？`,
        success: async (res) => {
          if (res.confirm) {
            uni.showLoading({ title: '发送中...' })
            try {
              const channelList = []
              if (channels.value.sms) channelList.push('sms')
              if (channels.value.wechat) channelList.push('wechat')

              for (const channel of channelList) {
                await api.sendReminders({
                  bill_ids: selectedTenants.value,
                  channel: channel,
                  template_type: selectedTemplate.value,
                  custom_content: selectedTemplate.value === 'custom' ? customContent.value : ''
                })
              }

              uni.hideLoading()
              uni.showToast({ title: '发送成功', icon: 'success' })
              setTimeout(() => {
                uni.navigateBack()
              }, 1000)
            } catch (e) {
              uni.hideLoading()
              uni.showToast({ title: '发送失败', icon: 'none' })
              console.error(e)
            }
          }
        }
      })
    }

    onMounted(() => {
      loadUnpaidBills()
    })

    return {
      tenants,
      selectedTenants,
      selectedTemplate,
      customContent,
      filterType,
      channels,
      templates,
      filteredTenants,
      isAllSelected,
      totalAmount,
      canSend,
      selectTemplate,
      toggleTenant,
      toggleSelectAll,
      getBillDesc,
      getDueInfo,
      sendReminders,
      formatMoney,
      formatDate
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 160rpx;
  min-height: 100vh;
  background: #f5f5f5;
}

.header-card {
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  padding: 40rpx 30rpx 50rpx;
  color: #fff;

  .header-title {
    display: block;
    font-size: 40rpx;
    font-weight: bold;
    margin-bottom: 10rpx;
  }

  .header-subtitle {
    font-size: 26rpx;
    opacity: 0.9;
  }
}

.card {
  margin: -20rpx 20rpx 20rpx;
  position: relative;
  z-index: 10;
}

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

.template-list {
  display: flex;
  flex-direction: column;
  gap: 15rpx;
}

.template-item {
  padding: 20rpx;
  border: 2rpx solid #e0e0e0;
  border-radius: 16rpx;
  background: #fafafa;
  transition: all 0.3s;

  &.active {
    border-color: #e53935;
    background: #fff5f5;
  }

  .template-header {
    display: flex;
    align-items: center;
    gap: 10rpx;
    margin-bottom: 10rpx;
  }

  .template-icon {
    font-size: 32rpx;
  }

  .template-name {
    font-size: 28rpx;
    font-weight: 500;
    color: #333;
  }

  .template-preview {
    font-size: 24rpx;
    color: #999;
    line-height: 1.5;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }
}

.custom-template {
  margin-top: 15rpx;

  .template-textarea {
    width: 100%;
    min-height: 160rpx;
    padding: 20rpx;
    border: 2rpx solid #e0e0e0;
    border-radius: 12rpx;
    font-size: 28rpx;
    box-sizing: border-box;
    background: #fff;
  }

  .char-count {
    display: block;
    text-align: right;
    font-size: 22rpx;
    color: #999;
    margin-top: 8rpx;
  }
}

.select-all {
  display: flex;
  align-items: center;
  gap: 8rpx;

  .select-all-text {
    font-size: 26rpx;
    color: #666;
  }
}

.filter-tabs {
  display: flex;
  gap: 10rpx;
  margin-bottom: 20rpx;

  .filter-tab {
    flex: 1;
    text-align: center;
    padding: 12rpx 0;
    font-size: 26rpx;
    color: #666;
    background: #f5f5f5;
    border-radius: 30rpx;

    &.active {
      background: #e53935;
      color: #fff;
      font-weight: 500;
    }
  }
}

.tenant-list {
  .tenant-item {
    display: flex;
    align-items: center;
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    gap: 15rpx;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .tenant-info {
    flex: 1;
    min-width: 0;
  }

  .tenant-name {
    display: block;
    font-size: 30rpx;
    font-weight: 500;
    color: #333;
    margin-bottom: 4rpx;
  }

  .tenant-bill {
    display: block;
    font-size: 24rpx;
    color: #999;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }

  .tenant-amount {
    text-align: right;
  }

  .amount {
    display: block;
    font-size: 32rpx;
    font-weight: bold;
  }

  .due-info {
    font-size: 22rpx;
    color: #999;
  }
}

.channel-options {
  display: flex;
  gap: 20rpx;
}

.channel-option {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  padding: 25rpx;
  border: 2rpx solid #e0e0e0;
  border-radius: 16rpx;
  background: #fafafa;

  &.active {
    border-color: #e53935;
    background: #fff5f5;
  }

  .channel-icon {
    font-size: 36rpx;
  }

  .channel-name {
    font-size: 28rpx;
    color: #333;
  }
}

.empty-state {
  padding: 80rpx 0;
  text-align: center;

  .empty-text {
    font-size: 28rpx;
    color: #999;
  }
}

.bottom-bar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fff;
  padding: 20rpx 30rpx;
  padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  display: flex;
  align-items: center;
  gap: 20rpx;
  box-shadow: 0 -2rpx 10rpx rgba(0, 0, 0, 0.05);
  z-index: 100;

  .summary-info {
    flex: 1;
  }

  .summary-text {
    display: block;
    font-size: 24rpx;
    color: #666;
    margin-bottom: 4rpx;
  }

  .summary-amount {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
  }

  .send-btn {
    min-width: 240rpx;
    height: 90rpx;
    line-height: 90rpx;
    background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
    color: #fff;
    font-size: 30rpx;
    font-weight: bold;
    border-radius: 45rpx;
    border: none;

    &[disabled] {
      opacity: 0.5;
    }
  }
}
</style>
