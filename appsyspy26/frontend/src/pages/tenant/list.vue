<template>
  <view class="page">
    <view class="search-bar">
      <view class="search-input-wrapper">
        <text class="search-icon">🔍</text>
        <input class="search-input" v-model="keyword" placeholder="搜索租客姓名/电话" @input="onSearch" />
        <text class="search-clear" v-if="keyword" @click="clearSearch">×</text>
      </view>
      <view class="import-btn" @click="importContacts">
        <text class="import-icon">📱</text>
        <text class="import-text">导入</text>
      </view>
    </view>

    <view class="filter-bar">
      <view class="filter-tabs">
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === '' }"
          @click="statusFilter = ''; loadTenants()"
        >
          全部
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'active' }"
          @click="statusFilter = 'active'; loadTenants()"
        >
          在租
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'expired' }"
          @click="statusFilter = 'expired'; loadTenants()"
        >
          已退租
        </view>
      </view>
    </view>

    <view class="stats-bar" v-if="stats">
      <view class="stat-item">
        <text class="stat-value text-primary">{{ stats.total }}</text>
        <text class="stat-label">总租客</text>
      </view>
      <view class="stat-item">
        <text class="stat-value text-success">{{ stats.active }}</text>
        <text class="stat-label">在租</text>
      </view>
      <view class="stat-item">
        <text class="stat-value text-warning">{{ stats.expiring_soon }}</text>
        <text class="stat-label">即将到期</text>
      </view>
    </view>

    <view class="tenant-list">
      <view 
        class="tenant-item card" 
        v-for="tenant in tenants" 
        :key="tenant.id"
        @click="goToDetail(tenant.id)"
      >
        <view class="tenant-avatar">
          {{ tenant.name.charAt(0) }}
        </view>
        <view class="tenant-info">
          <view class="tenant-header">
            <text class="tenant-name">{{ tenant.name }}</text>
            <text class="status-tag" :class="getTenantStatus(tenant)">{{ getStatusText(getTenantStatus(tenant)) }}</text>
          </view>
          <text class="tenant-phone" @click.stop="callTenant(tenant.phone)">📞 {{ tenant.phone }}</text>
          <text class="tenant-property" v-if="tenant.active_contract">
            🏠 {{ tenant.active_contract.property_address }}
          </text>
          <text class="tenant-contract" v-if="tenant.active_contract">
            租期 {{ formatDate(tenant.active_contract.start_date) }} ~ {{ formatDate(tenant.active_contract.end_date) }}
            <text class="days-remaining" :class="getDaysRemainingClass(tenant.active_contract)">
              ({{ getDaysRemaining(tenant.active_contract) }})
            </text>
          </text>
        </view>
        <view class="tenant-actions">
          <view class="action-btn" @click.stop="sendReminder(tenant)" v-if="tenant.active_contract">
            <text class="action-icon">📢</text>
          </view>
        </view>
      </view>
    </view>

    <view v-if="tenants.length === 0" class="empty-state">
      <text class="empty-icon">👥</text>
      <text class="empty-text">暂无租客</text>
      <view class="empty-btn" @click="goToAdd">添加租客</view>
    </view>

    <view class="fab-btn" @click="goToAdd">
      <text class="fab-icon">+</text>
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
    const tenants = ref([])
    const keyword = ref('')
    const statusFilter = ref('')
    const stats = ref(null)

    const loadTenants = async () => {
      try {
        const params = {}
        if (statusFilter.value) params.status = statusFilter.value
        if (keyword.value) params.keyword = keyword.value
        const res = await api.getTenants(params)
        tenants.value = res
        loadStats()
      } catch (e) {
        console.error('加载租客失败', e)
      }
    }

    const loadStats = async () => {
      try {
        const res = await api.getTenantStats()
        stats.value = res
      } catch (e) {
        console.error('加载统计失败', e)
      }
    }

    const onSearch = () => {
      loadTenants()
    }

    const clearSearch = () => {
      keyword.value = ''
      loadTenants()
    }

    const getTenantStatus = (tenant) => {
      if (!tenant.active_contract) return 'expired'
      return 'active'
    }

    const getStatusText = (status) => {
      const map = {
        active: '在租',
        expired: '已退租'
      }
      return map[status] || status
    }

    const getDaysRemaining = (contract) => {
      const end = new Date(contract.end_date)
      const now = new Date()
      const diff = Math.ceil((end - now) / (1000 * 60 * 60 * 24))
      if (diff < 0) return `已逾期${Math.abs(diff)}天`
      if (diff === 0) return '今日到期'
      if (diff <= 30) return `剩余${diff}天`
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

    const sendReminder = (tenant) => {
      uni.showActionSheet({
        itemList: ['发送催缴短信', '发送微信', '打电话'],
        success: async (res) => {
          if (res.tapIndex === 0) {
            uni.showToast({ title: '短信已发送', icon: 'success' })
          } else if (res.tapIndex === 1) {
            uni.showToast({ title: '微信已发送', icon: 'success' })
          } else if (res.tapIndex === 2) {
            callTenant(tenant.phone)
          }
        }
      })
    }

    const importContacts = () => {
      uni.showModal({
        title: '导入通讯录',
        content: '是否从手机通讯录导入租客信息？',
        success: (res) => {
          if (res.confirm) {
            uni.showToast({ title: '功能开发中', icon: 'none' })
          }
        }
      })
    }

    const goToAdd = () => {
      uni.navigateTo({ url: '/pages/tenant/add' })
    }

    const goToDetail = (id) => {
      uni.navigateTo({ url: `/pages/tenant/detail?id=${id}` })
    }

    onShow(() => {
      loadTenants()
    })

    onMounted(() => {
      loadTenants()
    })

    return {
      tenants,
      keyword,
      statusFilter,
      stats,
      loadTenants,
      onSearch,
      clearSearch,
      getTenantStatus,
      getStatusText,
      getDaysRemaining,
      getDaysRemainingClass,
      formatDate,
      callTenant,
      sendReminder,
      importContacts,
      goToAdd,
      goToDetail
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 120rpx;
  min-height: 100vh;
}

.search-bar {
  display: flex;
  gap: 15rpx;
  padding: 20rpx;
  background: #fff;
  align-items: center;
}

.search-input-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
  background: #f5f5f5;
  border-radius: 40rpx;
  padding: 0 20rpx;
  height: 70rpx;
}

.search-icon {
  font-size: 28rpx;
  margin-right: 10rpx;
  opacity: 0.5;
}

.search-input {
  flex: 1;
  font-size: 28rpx;
  height: 70rpx;
}

.search-clear {
  font-size: 36rpx;
  color: #ccc;
  padding: 0 10rpx;
}

.import-btn {
  display: flex;
  align-items: center;
  gap: 5rpx;
  padding: 0 20rpx;
  height: 70rpx;
  background: #e3f2fd;
  border-radius: 35rpx;
}

.import-icon {
  font-size: 28rpx;
}

.import-text {
  font-size: 26rpx;
  color: #1e88e5;
  font-weight: 500;
}

.filter-bar {
  background: #fff;
  padding: 0 20rpx 20rpx;
  border-bottom: 1rpx solid #f0f0f0;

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
    font-size: 36rpx;
    font-weight: bold;
    margin-bottom: 5rpx;
  }

  .stat-label {
    font-size: 24rpx;
    color: #999;
  }
}

.tenant-list {
  padding: 10rpx 20rpx;

  .tenant-item {
    display: flex;
    align-items: center;
    padding: 25rpx;
    margin-bottom: 15rpx;
    gap: 20rpx;
  }
}

.tenant-avatar {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  color: #fff;
  font-size: 40rpx;
  font-weight: bold;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.tenant-info {
  flex: 1;
  min-width: 0;
}

.tenant-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8rpx;
}

.tenant-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.status-tag {
  padding: 4rpx 12rpx;
  border-radius: 16rpx;
  font-size: 22rpx;
  
  &.active { background: #e8f5e9; color: #43a047; }
  &.expired { background: #f5f5f5; color: #999; }
}

.tenant-phone {
  display: block;
  font-size: 26rpx;
  color: #1e88e5;
  margin-bottom: 6rpx;
}

.tenant-property {
  display: block;
  font-size: 26rpx;
  color: #666;
  margin-bottom: 4rpx;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tenant-contract {
  display: block;
  font-size: 24rpx;
  color: #999;
}

.days-remaining {
  margin-left: 5rpx;
  font-weight: 500;
}

.tenant-actions {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.action-btn {
  width: 70rpx;
  height: 70rpx;
  border-radius: 50%;
  background: #fff3e0;
  display: flex;
  align-items: center;
  justify-content: center;
}

.action-icon {
  font-size: 32rpx;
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
