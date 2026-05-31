<template>
  <view class="page">
    <view class="form-card">
      <view class="form-item">
        <text class="form-label"><text class="required">*</text> 标题</text>
        <input class="form-input" v-model="form.title" placeholder="如：水管漏水、空调不制冷等" />
      </view>

      <view class="form-item">
        <text class="form-label"><text class="required">*</text> 选择房源</text>
        <picker :range="properties" range-key="address" @change="onPropertyChange" :value="propertyIndex">
          <view class="picker-input">
            <text v-if="selectedProperty">{{ selectedProperty.address }}</text>
            <text v-else class="placeholder">请选择房源</text>
            <text class="picker-arrow">›</text>
          </view>
        </picker>
      </view>

      <view class="form-item" v-if="availableTenants.length > 0">
        <text class="form-label">关联租客</text>
        <picker :range="availableTenants" range-key="name" @change="onTenantChange" :value="tenantIndex">
          <view class="picker-input">
            <text v-if="selectedTenant">{{ selectedTenant.name }} ({{ selectedTenant.phone }})</text>
            <text v-else class="placeholder">请选择租客（可选）</text>
            <text class="picker-arrow">›</text>
          </view>
        </picker>
      </view>

      <view class="form-item">
        <text class="form-label"><text class="required">*</text> 问题描述</text>
        <textarea class="form-textarea" v-model="form.description" placeholder="请详细描述维修事项..." />
      </view>

      <view class="form-row">
        <view class="form-item flex-1">
          <text class="form-label">维修费用(元)</text>
          <input class="form-input" type="digit" v-model="form.cost" placeholder="0" />
        </view>
        <view class="form-item flex-1">
          <text class="form-label">优先级</text>
          <picker :range="priorityOptions" @change="onPriorityChange" :value="priorityIndex">
            <view class="picker-input">
              <text>{{ priorityOptions[priorityIndex] }}</text>
              <text class="picker-arrow">›</text>
            </view>
          </picker>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">报修日期</text>
        <picker mode="date" :value="form.reported_date" @change="onDateChange">
          <view class="picker-input">
            <text>{{ form.reported_date }}</text>
            <text class="picker-arrow">›</text>
          </view>
        </picker>
      </view>

      <view class="form-item">
        <text class="form-label">现场照片</text>
        <view class="upload-area">
          <view class="upload-item" v-for="(img, index) in images" :key="index">
            <image :src="img" mode="aspectFill" class="upload-img" />
            <view class="upload-delete" @click="removeImage(index)">×</view>
          </view>
          <view class="upload-btn" v-if="images.length < 9" @click="chooseImage">
            <text class="upload-plus">+</text>
            <text class="upload-text">拍照</text>
          </view>
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">备注</text>
        <textarea class="form-textarea" v-model="form.notes" placeholder="维修人员、配件信息等..." />
      </view>
    </view>

    <view class="submit-bar">
      <button class="submit-btn" @click="submit">保存记录</button>
    </view>
  </view>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import api from '@/utils/api.js'

export default {
  setup() {
    const properties = ref([])
    const selectedProperty = ref(null)
    const propertyIndex = ref(-1)
    const availableTenants = ref([])
    const selectedTenant = ref(null)
    const tenantIndex = ref(-1)
    const priorityIndex = ref(1)
    const images = ref([])

    const priorityOptions = ['紧急', '一般', '低']
    const priorityValues = ['high', 'medium', 'low']

    const today = new Date()
    const form = ref({
      title: '',
      description: '',
      cost: '',
      priority: 'medium',
      reported_date: `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`,
      notes: ''
    })

    const preSelectedTenantId = ref(null)

    const loadProperties = async () => {
      try {
        const res = await api.getProperties()
        properties.value = res
      } catch (e) {
        console.error('加载房源失败', e)
      }
    }

    const onPropertyChange = (e) => {
      propertyIndex.value = e.detail.value
      selectedProperty.value = properties.value[e.detail.value]
      loadTenants()
    }

    const loadTenants = async () => {
      if (!selectedProperty.value) return
      try {
        const res = await api.getTenants({ property_id: selectedProperty.value.id })
        availableTenants.value = res
      } catch (e) {
        console.error('加载租客失败', e)
      }
    }

    const onTenantChange = (e) => {
      tenantIndex.value = e.detail.value
      selectedTenant.value = availableTenants.value[e.detail.value]
    }

    const onPriorityChange = (e) => {
      priorityIndex.value = e.detail.value
      form.value.priority = priorityValues[e.detail.value]
    }

    const onDateChange = (e) => {
      form.value.reported_date = e.detail.value
    }

    const chooseImage = () => {
      uni.chooseImage({
        count: 9 - images.value.length,
        sourceType: ['camera', 'album'],
        success: (res) => {
          images.value = images.value.concat(res.tempFilePaths)
        }
      })
    }

    const removeImage = (index) => {
      images.value.splice(index, 1)
    }

    const validate = () => {
      if (!form.value.title) {
        uni.showToast({ title: '请输入标题', icon: 'none' })
        return false
      }
      if (!selectedProperty.value) {
        uni.showToast({ title: '请选择房源', icon: 'none' })
        return false
      }
      if (!form.value.description) {
        uni.showToast({ title: '请输入问题描述', icon: 'none' })
        return false
      }
      return true
    }

    const submit = async () => {
      if (!validate()) return

      uni.showLoading({ title: '保存中...' })
      try {
        const data = {
          property_id: selectedProperty.value.id,
          tenant_id: selectedTenant.value ? selectedTenant.value.id : null,
          title: form.value.title,
          description: form.value.description,
          cost: form.value.cost ? parseFloat(form.value.cost) : 0,
          priority: form.value.priority,
          reported_date: form.value.reported_date,
          status: 'pending',
          notes: form.value.notes
        }
        await api.createMaintenanceRecord(data)
        uni.hideLoading()
        uni.showToast({ title: '保存成功', icon: 'success' })
        setTimeout(() => {
          uni.navigateBack()
        }, 1000)
      } catch (e) {
        uni.hideLoading()
        uni.showToast({ title: '保存失败', icon: 'none' })
        console.error(e)
      }
    }

    onMounted(() => {
      loadProperties()
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      if (currentPage.options.tenant_id) {
        preSelectedTenantId.value = currentPage.options.tenant_id
      }
    })

    return {
      properties,
      selectedProperty,
      propertyIndex,
      availableTenants,
      selectedTenant,
      tenantIndex,
      priorityIndex,
      priorityOptions,
      images,
      form,
      loadProperties,
      onPropertyChange,
      onTenantChange,
      onPriorityChange,
      onDateChange,
      chooseImage,
      removeImage,
      submit
    }
  }
}
</script>

<style lang="scss">
.page {
  padding: 20rpx;
  padding-bottom: 140rpx;
  min-height: 100vh;
}

.form-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 10rpx 30rpx;
}

.form-item {
  padding: 25rpx 0;
  border-bottom: 1rpx solid #f0f0f0;

  &:last-child {
    border-bottom: none;
  }
}

.form-row {
  display: flex;
  gap: 30rpx;

  .flex-1 {
    flex: 1;
  }
}

.form-label {
  display: block;
  font-size: 28rpx;
  color: #333;
  margin-bottom: 15rpx;
  font-weight: 500;

  .required {
    color: #e53935;
    margin-right: 5rpx;
  }
}

.form-input {
  width: 100%;
  height: 80rpx;
  font-size: 30rpx;
  color: #333;
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 0 20rpx;
  box-sizing: border-box;
}

.form-textarea {
  width: 100%;
  min-height: 120rpx;
  font-size: 30rpx;
  color: #333;
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 20rpx;
  box-sizing: border-box;
}

.picker-input {
  width: 100%;
  height: 80rpx;
  font-size: 30rpx;
  color: #333;
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 0 20rpx;
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: space-between;

  .placeholder {
    color: #999;
  }

  .picker-arrow {
    color: #ccc;
    font-size: 36rpx;
  }
}

.upload-area {
  display: flex;
  flex-wrap: wrap;
  gap: 15rpx;
  margin-top: 15rpx;
}

.upload-item {
  position: relative;
  width: 180rpx;
  height: 180rpx;
  border-radius: 12rpx;
  overflow: hidden;
}

.upload-img {
  width: 100%;
  height: 100%;
}

.upload-delete {
  position: absolute;
  top: 0;
  right: 0;
  width: 40rpx;
  height: 40rpx;
  background: rgba(0, 0, 0, 0.6);
  color: #fff;
  font-size: 32rpx;
  line-height: 40rpx;
  text-align: center;
  border-bottom-left-radius: 12rpx;
}

.upload-btn {
  width: 180rpx;
  height: 180rpx;
  border: 2rpx dashed #ccc;
  border-radius: 12rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  background: #fafafa;
}

.upload-plus {
  font-size: 60rpx;
  color: #ccc;
  line-height: 1;
  margin-bottom: 5rpx;
}

.upload-text {
  font-size: 24rpx;
  color: #999;
}

.submit-bar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  background: #fff;
  padding: 20rpx 30rpx;
  padding-bottom: calc(20rpx + env(safe-area-inset-bottom));
  box-shadow: 0 -2rpx 10rpx rgba(0, 0, 0, 0.05);
  z-index: 100;
}

.submit-btn {
  width: 100%;
  height: 90rpx;
  line-height: 90rpx;
  background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
  color: #fff;
  font-size: 32rpx;
  font-weight: bold;
  border-radius: 45rpx;
  border: none;
}
</style>
