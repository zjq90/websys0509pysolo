<template>
  <view class="page" v-if="property">
    <swiper class="image-swiper" v-if="property.images && property.images.length > 0">
      <swiper-item v-for="(img, index) in property.images" :key="index">
        <image :src="getImageUrl(img.image_path)" mode="aspectFill" class="swiper-img" />
      </swiper-item>
    </swiper>

    <view class="no-image" v-else>
      <text class="no-image-icon">🏠</text>
    </view>

    <view class="info-card card">
      <view class="info-header">
        <view class="info-title">
          <text class="address">{{ property.address }}</text>
          <text class="status-tag" :class="property.status">{{ getStatusText(property.status) }}</text>
        </view>
        <text class="district">{{ property.district }}</text>
      </view>

      <view class="rent-row">
        <view class="rent-info">
          <text class="rent-amount">¥{{ formatMoney(property.rent_amount) }}</text>
          <text class="rent-unit">/{{ getCycleUnit(property.payment_cycle) }}</text>
        </view>
        <text class="deposit">押金 ¥{{ formatMoney(property.deposit) }}</text>
      </view>

      <view class="info-meta">
        <view class="meta-item">
          <text class="meta-label">户型</text>
          <text class="meta-value">{{ property.house_type }}</text>
        </view>
        <view class="meta-item">
          <text class="meta-label">面积</text>
          <text class="meta-value">{{ property.area }}㎡</text>
        </view>
        <view class="meta-item">
          <text class="meta-label">付款</text>
          <text class="meta-value">{{ formatCycle(property.payment_cycle) }}</text>
        </view>
        <view class="meta-item" v-if="property.building">
          <text class="meta-label">楼栋</text>
          <text class="meta-value">{{ property.building }}</text>
        </view>
        <view class="meta-item" v-if="property.room_number">
          <text class="meta-label">房间</text>
          <text class="meta-value">{{ property.room_number }}</text>
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="property.current_tenant">
      <view class="section-header">
        <text class="section-title">当前租客</text>
        <view class="action-btn" @click="goToTenantDetail(property.current_tenant.id)">
          <text class="text-primary">查看详情</text>
        </view>
      </view>
      <view class="tenant-info">
        <view class="tenant-avatar">👤</view>
        <view class="tenant-detail">
          <text class="tenant-name">{{ property.current_tenant.name }}</text>
          <text class="tenant-phone">{{ property.current_tenant.phone }}</text>
          <text class="contract-info" v-if="property.active_contract">
            租期 {{ formatDate(property.active_contract.start_date) }} ~ {{ formatDate(property.active_contract.end_date) }}
          </text>
        </view>
        <view class="contact-btn" @click="callTenant(property.current_tenant.phone)">
          📞
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="property.appliances">
      <view class="section-header">
        <text class="section-title">家电配置</text>
      </view>
      <text class="section-content">{{ property.appliances }}</text>
    </view>

    <view class="section-card card" v-if="property.notes">
      <view class="section-header">
        <text class="section-title">备注信息</text>
      </view>
      <text class="section-content">{{ property.notes }}</text>
    </view>

    <view class="section-card card">
      <view class="section-header">
        <text class="section-title">操作</text>
      </view>
      <view class="action-list">
        <view class="action-item" @click="editProperty">
          <text class="action-icon">✏️</text>
          <text class="action-text">编辑房源</text>
          <text class="action-arrow">›</text>
        </view>
        <view class="action-item" @click="addTenant" v-if="property.status === 'vacant'">
          <text class="action-icon">👤</text>
          <text class="action-text">添加租客</text>
          <text class="action-arrow">›</text>
        </view>
        <view class="action-item" @click="viewBills">
          <text class="action-icon">📄</text>
          <text class="action-text">账单记录</text>
          <text class="action-arrow">›</text>
        </view>
        <view class="action-item" @click="viewMaintenance">
          <text class="action-icon">🔧</text>
          <text class="action-text">维修记录</text>
          <text class="action-arrow">›</text>
        </view>
        <view class="action-item" @click="viewUtilities">
          <text class="action-icon">💡</text>
          <text class="action-text">水电记录</text>
          <text class="action-arrow">›</text>
        </view>
      </view>
    </view>

    <view class="bottom-actions">
      <button class="btn btn-secondary" @click="toggleStatus" v-if="property.status !== 'maintenance'">
        {{ property.status === 'occupied' ? '标记为空置' : '标记为在租' }}
      </button>
      <button class="btn btn-danger" @click="deleteProperty">删除房源</button>
    </view>
  </view>
</template>

<script>
import { ref, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import api from '@/utils/api.js'
import { formatMoney, formatDate } from '@/utils/format.js'

export default {
  setup() {
    const property = ref(null)
    const propertyId = ref(null)

    const loadProperty = async () => {
      if (!propertyId.value) return
      try {
        const res = await api.getPropertyDetail(propertyId.value)
        property.value = res
      } catch (e) {
        console.error('加载房源详情失败', e)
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

    const getImageUrl = (path) => path

    const callTenant = (phone) => {
      if (phone) {
        uni.makePhoneCall({ phoneNumber: phone })
      }
    }

    const goToTenantDetail = (id) => {
      uni.navigateTo({ url: `/pages/tenant/detail?id=${id}` })
    }

    const editProperty = () => {
      uni.navigateTo({ url: `/pages/property/add?id=${propertyId.value}` })
    }

    const addTenant = () => {
      uni.navigateTo({ url: `/pages/tenant/add?property_id=${propertyId.value}` })
    }

    const viewBills = () => {
      uni.navigateTo({ url: `/pages/bill/list?property_id=${propertyId.value}` })
    }

    const viewMaintenance = () => {
      uni.navigateTo({ url: `/pages/maintenance/list?property_id=${propertyId.value}` })
    }

    const viewUtilities = () => {
      uni.navigateTo({ url: `/pages/utility/list?property_id=${propertyId.value}` })
    }

    const toggleStatus = () => {
      uni.showModal({
        title: '确认操作',
        content: `确定要${property.value.status === 'occupied' ? '标记为空置' : '标记为在租'}吗？`,
        success: async (res) => {
          if (res.confirm) {
            try {
              const newStatus = property.value.status === 'occupied' ? 'vacant' : 'occupied'
              await api.updateProperty(propertyId.value, { status: newStatus })
              uni.showToast({ title: '操作成功', icon: 'success' })
              loadProperty()
            } catch (e) {
              uni.showToast({ title: '操作失败', icon: 'none' })
            }
          }
        }
      })
    }

    const deleteProperty = () => {
      uni.showModal({
        title: '确认删除',
        content: '确定要删除该房源吗？相关数据将一并删除。',
        confirmColor: '#e53935',
        success: async (res) => {
          if (res.confirm) {
            try {
              await api.deleteProperty(propertyId.value)
              uni.showToast({ title: '删除成功', icon: 'success' })
              setTimeout(() => {
                uni.navigateBack()
              }, 1000)
            } catch (e) {
              uni.showToast({ title: '删除失败', icon: 'none' })
            }
          }
        }
      })
    }

    onShow(() => {
      loadProperty()
    })

    onMounted(() => {
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      propertyId.value = currentPage.options.id
      loadProperty()
    })

    return {
      property,
      loadProperty,
      getStatusText,
      formatCycle,
      getCycleUnit,
      getImageUrl,
      formatMoney,
      formatDate,
      callTenant,
      goToTenantDetail,
      editProperty,
      addTenant,
      viewBills,
      viewMaintenance,
      viewUtilities,
      toggleStatus,
      deleteProperty
    }
  }
}
</script>

<style lang="scss">
.page {
  padding-bottom: 140rpx;
  min-height: 100vh;
}

.image-swiper {
  width: 100%;
  height: 400rpx;
}

.swiper-img {
  width: 100%;
  height: 100%;
}

.no-image {
  width: 100%;
  height: 400rpx;
  background: #f5f5f5;
  display: flex;
  align-items: center;
  justify-content: center;

  .no-image-icon {
    font-size: 120rpx;
    opacity: 0.3;
  }
}

.info-card {
  margin: 20rpx;
  margin-top: -30rpx;
  position: relative;
  z-index: 10;
}

.info-header {
  margin-bottom: 20rpx;

  .info-title {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 8rpx;
  }

  .address {
    flex: 1;
    font-size: 36rpx;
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

  .district {
    font-size: 26rpx;
    color: #999;
  }
}

.rent-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  margin-bottom: 25rpx;
  padding-bottom: 25rpx;
  border-bottom: 1rpx solid #f0f0f0;
}

.rent-info {
  display: flex;
  align-items: baseline;
}

.rent-amount {
  font-size: 48rpx;
  font-weight: bold;
  color: #e53935;
}

.rent-unit {
  font-size: 26rpx;
  color: #999;
  margin-left: 5rpx;
}

.deposit {
  font-size: 28rpx;
  color: #666;
}

.info-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 30rpx;
}

.meta-item {
  display: flex;
  flex-direction: column;
  gap: 5rpx;
}

.meta-label {
  font-size: 24rpx;
  color: #999;
}

.meta-value {
  font-size: 28rpx;
  color: #333;
  font-weight: 500;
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

  .section-content {
    font-size: 28rpx;
    color: #666;
    line-height: 1.6;
  }

  .action-btn {
    font-size: 26rpx;
  }
}

.tenant-info {
  display: flex;
  align-items: center;
  gap: 20rpx;
}

.tenant-avatar {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: #e3f2fd;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 50rpx;
}

.tenant-detail {
  flex: 1;
}

.tenant-name {
  display: block;
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 6rpx;
}

.tenant-phone {
  display: block;
  font-size: 26rpx;
  color: #666;
  margin-bottom: 4rpx;
}

.contract-info {
  display: block;
  font-size: 24rpx;
  color: #999;
}

.contact-btn {
  width: 80rpx;
  height: 80rpx;
  border-radius: 50%;
  background: #e8f5e9;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36rpx;
}

.action-list {
  .action-item {
    display: flex;
    align-items: center;
    padding: 25rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .action-icon {
    width: 60rpx;
    font-size: 36rpx;
    margin-right: 20rpx;
  }

  .action-text {
    flex: 1;
    font-size: 30rpx;
    color: #333;
  }

  .action-arrow {
    font-size: 36rpx;
    color: #ccc;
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

.btn-danger {
  background: #e53935;
  color: #fff;
}
</style>
