<template>
  <view class="page">
    <view class="filter-bar">
      <view class="filter-tabs">
        <view 
          class="filter-tab" 
          :class="{ active: filter === 'all' }"
          @click="filter = 'all'; loadReminders()"
        >
          全部
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: filter === 'unsent' }"
          @click="filter = 'unsent'; loadReminders()"
        >
          待发送
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: filter === 'sent' }"
          @click="filter = 'sent'; loadReminders()"
        >
          已发送
        </view>
      </view>
    </view>

    <view class="reminder-list">
      <view 
        class="reminder-item card" 
        v-for="reminder in reminders" 
        :key="reminder.id"
      >
        <view class="reminder-header">
          <view class="reminder-type" :class="reminder.reminder_type">
            {{ getTypeIcon(reminder.reminder_type) }}
          </view>
          <view class="reminder-info">
            <text class="reminder-title">{{ reminder.title }}</text>
            <text class="reminder-subtitle">{{ reminder.tenant_name }} · {{ reminder.property_address }}</text>
          </view>
          <text class="reminder-status" :class="reminder.is_sent ? 'sent' : 'unsent'">
            {{ reminder.is_sent ? '已发送' : '待发送' }}
          </text>
        </view>
        
        <view class="reminder-content">
          {{ reminder.content }}
        </view>

        <view class="reminder-footer">
          <text class="reminder-date">
            {{ reminder.is_sent ? '发送时间' : '提醒时间' }}：{{ formatDate(reminder.reminder_date) }}
          </text>
          <view class="reminder-actions" v-if="!reminder.is_sent">
            <button class="action-btn" @click="sendReminder(reminder)">发送</button>
          </view>
          <view class="reminder-actions" v-else>
            <text class="channel-text" v-if="reminder.send_channel">
              渠道：{{ getChannelText(reminder.send_channel) }}
            </text>
          </view>
        </view>
      </view>
    </view>

    <view v-if="reminders.length === 0" class="empty-state">
      <text class="empty-icon">🔔</text>
      <text class="empty-text">暂无提醒</text>
    </view>
  </view>
</template>

<script>
import { ref, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import api from '@/utils/api.js'
import { formatDate } from '@/utils/format.js'

export default {
  setup() {
    const reminders = ref([])
    const filter = ref('all')

    const loadReminders = async () => {
      try {
        const params = {}
        if (filter.value === 'sent') params.is_sent = true
        if (filter.value === 'unsent') params.is_sent = false
        const res = await api.getReminders(params)
        reminders.value = res
      } catch (e) {
        console.error('加载提醒失败', e)
      }
    }

    const getTypeIcon = (type) => {
      const map = {
        rent_reminder: '💡',
        overdue_reminder: '⚠️',
        contract_expiry: '📅'
      }
      return map[type] || '🔔'
    }

    const getChannelText = (channel) => {
      const map = {
        sms: '短信',
        wechat: '微信',
        app: 'APP推送'
      }
      return map[channel] || channel
    }

    const sendReminder = async (reminder) => {
      uni.showActionSheet({
        itemList: ['发送短信', '发送微信'],
        success: async (res) => {
          const channels = ['sms', 'wechat']
          try {
            await api.sendReminders({
              reminder_ids: [reminder.id],
              channel: channels[res.tapIndex]
            })
            uni.showToast({ title: '发送成功', icon: 'success' })
            loadReminders()
          } catch (e) {
            uni.showToast({ title: '发送失败', icon: 'none' })
          }
        }
      })
    }

    onShow(() => {
      loadReminders()
    })

    onMounted(() => {
      loadReminders()
    })

    return {
      reminders,
      filter,
      loadReminders,
      getTypeIcon,
      getChannelText,
      sendReminder,
      formatDate
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 40rpx;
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

.reminder-list {
  padding: 20rpx;

  .reminder-item {
    margin-bottom: 20rpx;
  }
}

.reminder-header {
  display: flex;
  align-items: center;
  gap: 15rpx;
  margin-bottom: 15rpx;
}

.reminder-type {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36rpx;
  flex-shrink: 0;

  &.rent_reminder { background: #e3f2fd; }
  &.overdue_reminder { background: #ffebee; }
  &.contract_expiry { background: #fff3e0; }
}

.reminder-info {
  flex: 1;
  min-width: 0;
}

.reminder-title {
  display: block;
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 4rpx;
}

.reminder-subtitle {
  display: block;
  font-size: 24rpx;
  color: #999;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.reminder-status {
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  font-size: 22rpx;
  flex-shrink: 0;

  &.sent {
    background: #e8f5e9;
    color: #43a047;
  }

  &.unsent {
    background: #fff3e0;
    color: #fb8c00;
  }
}

.reminder-content {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
  padding: 15rpx;
  background: #f8f8f8;
  border-radius: 12rpx;
  margin-bottom: 15rpx;
}

.reminder-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.reminder-date {
  font-size: 24rpx;
  color: #999;
}

.action-btn {
  padding: 10rpx 30rpx;
  background: #e53935;
  color: #fff;
  font-size: 24rpx;
  border-radius: 30rpx;
  border: none;
}

.channel-text {
  font-size: 24rpx;
  color: #999;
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
  }
}
</style>
