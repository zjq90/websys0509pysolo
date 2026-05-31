<template>
  <view class="page">
    <view class="filter-bar">
      <view class="filter-tabs">
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === '' }"
          @click="statusFilter = ''; loadProperties()"
        >
          全部
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'occupied' }"
          @click="statusFilter = 'occupied'; loadProperties()"
        >
          在租
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'vacant' }"
          @click="statusFilter = 'vacant'; loadProperties()"
        >
          空置
        </view>
        <view 
          class="filter-tab" 
          :class="{ active: statusFilter === 'maintenance' }"
          @click="statusFilter = 'maintenance'; loadProperties()"
        >
          维修
        </view>
      </view>
    </view>

    <view class="group-list">
      <view class="group" v-for="(properties, district) in groupedProperties" :key="district">
        <view class="group-header">
          <text class="group-title">{{ district }}</text>
          <text class="group-count">{{ properties.length }}套</text>
        </view>
        
        <view 
          class="property-item card" 
          v-for="property in properties" 
          :key="property.id"
          @click="goToDetail(property.id)"
        >
          <view class="property-images" v-if="property.images && property.images.length > 0">
            <image 
              :src="getImageUrl(property.images[0].image_path)" 
              mode="aspectFill"
              class="property-img"
            />
            <view class="image-count" v-if="property.images.length > 1">
              {{ property.images.length }}张
            </view>
          </view>
          
          <view class="property-info">
            <view class="property-header">
              <text class="property-address">{{ property.address }}</text>
              <text class="status-tag" :class="property.status">{{ getStatusText(property.status) }}</text>
            </view>
            
            <view class="property-meta">
              <text class="meta-item">{{ property.house_type }}</text>
              <text class="meta-item">{{ property.area }}㎡</text>
              <text class="meta-item">{{ formatCycle(property.payment_cycle) }}</text>
            </view>
            
            <view class="property-footer">
              <view class="rent-info">
                <text class="rent-amount">¥{{ formatMoney(property.rent_amount) }}</text>
                <text class="rent-unit">/{{ getCycleUnit(property.payment_cycle) }}</text>
              </view>
              <text class="deposit-info">押金 ¥{{ formatMoney(property.deposit) }}</text>
            </view>

            <view class="property-tenant" v-if="property.current_tenant">
              <text class="tenant-label">租客：</text>
              <text class="tenant-name">{{ property.current_tenant.name }}</text>
              <text class="tenant-phone">{{ property.current_tenant.phone }}</text>
            </view>
          </view>
        </view>
      </view>
    </view>

    <view v-if="properties.length === 0" class="empty-state">
      <text class="empty-icon">🏠</text>
      <text class="empty-text">暂无房源</text>
      <view class="empty-btn" @click="goToAdd">添加房源</view>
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
import { formatMoney } from '@/utils/format.js'

export default {
  setup() {
    const properties = ref([])
    const statusFilter = ref('')

    const groupedProperties = computed(() => {
      const groups = {}
      properties.value.forEach(p => {
        const key = p.district || '未分组'
        if (!groups[key]) groups[key] = []
        groups[key].push(p)
      })
      return groups
    })

    const loadProperties = async () => {
      try {
        const params = {}
        if (statusFilter.value) params.status = statusFilter.value
        const res = await api.getProperties(params)
        properties.value = res
      } catch (e) {
        console.error('加载房源失败', e)
      }
    }

    const getStatusText = (status) => {
      const map = {
        vacant: '空置',
        occupied: '在租',
        maintenance: '维修'
      }
      return map[status] || status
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

    const getCycleUnit = (cycle) => {
      const map = {
        monthly: '月',
        quarterly: '季',
        half_yearly: '半年',
        yearly: '年'
      }
      return map[cycle] || '月'
    }

    const getImageUrl = (path) => {
      return path
    }

    const goToAdd = () => {
      uni.navigateTo({ url: '/pages/property/add' })
    }

    const goToDetail = (id) => {
      uni.navigateTo({ url: `/pages/property/detail?id=${id}` })
    }

    onShow(() => {
      loadProperties()
    })

    onMounted(() => {
      loadProperties()
    })

    return {
      properties,
      statusFilter,
      groupedProperties,
      loadProperties,
      getStatusText,
      formatCycle,
      getCycleUnit,
      getImageUrl,
      formatMoney,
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
    padding: 16rpx 0;
    font-size: 28rpx;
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

.group-list {
  .group {
    margin: 20rpx;
  }

  .group-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 15rpx;
    padding: 0 10rpx;
  }

  .group-title {
    font-size: 30rpx;
    font-weight: bold;
    color: #333;
  }

  .group-count {
    font-size: 26rpx;
    color: #999;
  }
}

.property-item {
  margin-bottom: 20rpx;
  padding: 0;
  overflow: hidden;
}

.property-images {
  position: relative;
  width: 100%;
  height: 300rpx;

  .property-img {
    width: 100%;
    height: 100%;
  }

  .image-count {
    position: absolute;
    right: 20rpx;
    bottom: 20rpx;
    background: rgba(0, 0, 0, 0.6);
    color: #fff;
    padding: 6rpx 16rpx;
    border-radius: 20rpx;
    font-size: 24rpx;
  }
}

.property-info {
  padding: 25rpx;

  .property-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 15rpx;
  }

  .property-address {
    flex: 1;
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
    margin-right: 15rpx;
    line-height: 1.3;
  }

  .status-tag {
    padding: 6rpx 16rpx;
    border-radius: 20rpx;
    font-size: 24rpx;
    flex-shrink: 0;
    
    &.vacant { background: #e8f5e9; color: #43a047; }
    &.occupied { background: #e3f2fd; color: #1e88e5; }
    &.maintenance { background: #fff3e0; color: #fb8c00; }
  }

  .property-meta {
    display: flex;
    gap: 20rpx;
    margin-bottom: 20rpx;
  }

  .meta-item {
    font-size: 26rpx;
    color: #666;
    padding: 6rpx 16rpx;
    background: #f5f5f5;
    border-radius: 8rpx;
  }

  .property-footer {
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    margin-bottom: 15rpx;
  }

  .rent-info {
    display: flex;
    align-items: baseline;
  }

  .rent-amount {
    font-size: 40rpx;
    font-weight: bold;
    color: #e53935;
  }

  .rent-unit {
    font-size: 24rpx;
    color: #999;
    margin-left: 5rpx;
  }

  .deposit-info {
    font-size: 26rpx;
    color: #999;
  }

  .property-tenant {
    padding-top: 15rpx;
    border-top: 1rpx solid #f0f0f0;
    display: flex;
    align-items: center;
    gap: 10rpx;
    flex-wrap: wrap;
  }

  .tenant-label {
    font-size: 26rpx;
    color: #999;
  }

  .tenant-name {
    font-size: 26rpx;
    color: #333;
    font-weight: 500;
  }

  .tenant-phone {
    font-size: 26rpx;
    color: #666;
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
