<template>
  <view class="page">
    <view class="filter-bar">
      <picker :range="properties" range-key="address" @change="onPropertyChange" :value="propertyIndex">
        <view class="property-picker">
          <text v-if="selectedProperty">{{ selectedProperty.address }}</text>
          <text v-else class="placeholder">选择房源</text>
          <text class="picker-arrow">›</text>
        </view>
      </picker>
    </view>

    <view class="type-tabs">
      <view 
        class="type-tab" 
        :class="{ active: type === t.value }"
        v-for="t in types" 
        :key="t.value"
        @click="type = t.value; loadRecords()"
      >
        <text class="tab-icon">{{ t.icon }}</text>
        <text class="tab-text">{{ t.label }}</text>
      </view>
    </view>

    <view class="stats-card" v-if="currentStats">
      <view class="stats-row">
        <view class="stat-item">
          <text class="stat-value">{{ currentStats.current_reading || 0 }}</text>
          <text class="stat-label">当前读数</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">{{ currentStats.usage || 0 }}</text>
          <text class="stat-label">本期用量</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">¥{{ formatMoney(currentStats.amount || 0) }}</text>
          <text class="stat-label">本期费用</text>
        </view>
      </view>
    </view>

    <view class="section-card card" v-if="selectedProperty">
      <view class="section-header">
        <text class="section-title">录入读数</text>
      </view>
      <view class="input-form">
        <view class="form-row">
          <view class="form-item flex-1">
            <text class="form-label">上期读数</text>
            <input 
              class="form-input" 
              type="digit" 
              v-model="form.last_reading" 
              placeholder="0"
              disabled
            />
          </view>
          <view class="form-item flex-1">
            <text class="form-label">本期读数</text>
            <input 
              class="form-input" 
              type="digit" 
              v-model="form.current_reading" 
              placeholder="请输入读数"
            />
          </view>
        </view>
        <view class="form-row">
          <view class="form-item flex-1">
            <text class="form-label">用量</text>
            <input class="form-input" type="digit" v-model="calculatedUsage" placeholder="自动计算" disabled />
          </view>
          <view class="form-item flex-1">
            <text class="form-label">单价</text>
            <input class="form-input" type="digit" v-model="form.unit_price" placeholder="请输入单价" />
          </view>
        </view>
        <view class="form-row">
          <view class="form-item flex-1">
            <text class="form-label">费用金额</text>
            <input class="form-input" type="digit" v-model="calculatedAmount" placeholder="自动计算" disabled />
          </view>
          <view class="form-item flex-1">
            <text class="form-label">记录日期</text>
            <picker mode="date" :value="form.reading_date" @change="onDateChange">
              <view class="picker-input">
                <text>{{ form.reading_date }}</text>
                <text class="picker-arrow">›</text>
              </view>
            </picker>
          </view>
        </view>
        <view class="form-item">
          <text class="form-label">上传缴费凭证</text>
          <view class="upload-area">
            <view class="upload-item" v-for="(img, index) in images" :key="index">
              <image :src="img" mode="aspectFill" class="upload-img" />
              <view class="upload-delete" @click="removeImage(index)">×</view>
            </view>
            <view class="upload-btn" v-if="images.length < 3" @click="chooseImage">
              <text class="upload-plus">+</text>
              <text class="upload-text">拍照</text>
            </view>
          </view>
        </view>
        <view class="form-item">
          <text class="form-label">备注</text>
          <input class="form-input" v-model="form.notes" placeholder="可选" />
        </view>
        <button class="submit-btn" @click="submit">保存记录</button>
      </view>
    </view>

    <view class="section-card card" v-if="records.length > 0">
      <view class="section-header">
        <text class="section-title">历史记录</text>
      </view>
      <view class="record-list">
        <view class="record-item" v-for="record in records" :key="record.id">
          <view class="record-header">
            <text class="record-date">{{ formatDate(record.reading_date) }}</text>
            <text class="record-amount">¥{{ formatMoney(record.amount) }}</text>
          </view>
          <view class="record-detail">
            <text class="detail-item">上期：{{ record.last_reading }}</text>
            <text class="detail-item">本期：{{ record.current_reading }}</text>
            <text class="detail-item">用量：{{ record.usage }}</text>
            <text class="detail-item">单价：¥{{ formatMoney(record.unit_price) }}</text>
          </view>
        </view>
      </view>
    </view>

    <view v-if="!selectedProperty" class="empty-state">
      <text class="empty-icon">💡</text>
      <text class="empty-text">请先选择房源</text>
    </view>
  </view>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import api from '@/utils/api.js'
import { formatMoney, formatDate } from '@/utils/format.js'

export default {
  setup() {
    const properties = ref([])
    const selectedProperty = ref(null)
    const propertyIndex = ref(-1)
    const type = ref('electricity')
    const records = ref([])
    const images = ref([])

    const today = new Date()
    const form = ref({
      last_reading: '',
      current_reading: '',
      unit_price: '',
      reading_date: `${today.getFullYear()}-${String(today.getMonth() + 1).padStart(2, '0')}-${String(today.getDate()).padStart(2, '0')}`,
      notes: ''
    })

    const types = [
      { value: 'electricity', label: '电费', icon: '⚡' },
      { value: 'water', label: '水费', icon: '💧' },
      { value: 'gas', label: '燃气费', icon: '🔥' }
    ]

    const calculatedUsage = computed(() => {
      const last = parseFloat(form.value.last_reading) || 0
      const current = parseFloat(form.value.current_reading) || 0
      return Math.max(0, current - last).toFixed(2)
    })

    const calculatedAmount = computed(() => {
      const usage = parseFloat(calculatedUsage.value) || 0
      const price = parseFloat(form.value.unit_price) || 0
      return (usage * price).toFixed(2)
    })

    const currentStats = computed(() => {
      if (records.value.length === 0) return null
      const latest = records.value[0]
      return {
        current_reading: latest.current_reading,
        usage: latest.usage,
        amount: latest.amount
      }
    })

    const loadProperties = async () => {
      try {
        const res = await api.getProperties({ status: 'occupied' })
        properties.value = res
      } catch (e) {
        console.error('加载房源失败', e)
      }
    }

    const loadRecords = async () => {
      if (!selectedProperty.value) return
      try {
        const res = await api.getUtilityRecords({
          property_id: selectedProperty.value.id,
          utility_type: type.value
        })
        records.value = res
        if (res.length > 0) {
          form.value.last_reading = res[0].current_reading
        } else {
          form.value.last_reading = ''
        }
      } catch (e) {
        console.error('加载记录失败', e)
      }
    }

    const onPropertyChange = (e) => {
      propertyIndex.value = e.detail.value
      selectedProperty.value = properties.value[e.detail.value]
      form.value.last_reading = ''
      form.value.current_reading = ''
      loadRecords()
    }

    const onDateChange = (e) => {
      form.value.reading_date = e.detail.value
    }

    const chooseImage = () => {
      uni.chooseImage({
        count: 3 - images.value.length,
        sourceType: ['camera', 'album'],
        success: (res) => {
          images.value = images.value.concat(res.tempFilePaths)
        }
      })
    }

    const removeImage = (index) => {
      images.value.splice(index, 1)
    }

    const submit = async () => {
      if (!selectedProperty.value) {
        uni.showToast({ title: '请选择房源', icon: 'none' })
        return
      }
      if (!form.value.current_reading) {
        uni.showToast({ title: '请输入本期读数', icon: 'none' })
        return
      }
      if (!form.value.unit_price) {
        uni.showToast({ title: '请输入单价', icon: 'none' })
        return
      }

      uni.showLoading({ title: '保存中...' })
      try {
        const data = {
          property_id: selectedProperty.value.id,
          utility_type: type.value,
          last_reading: parseFloat(form.value.last_reading) || 0,
          current_reading: parseFloat(form.value.current_reading),
          usage: parseFloat(calculatedUsage.value),
          unit_price: parseFloat(form.value.unit_price),
          amount: parseFloat(calculatedAmount.value),
          reading_date: form.value.reading_date,
          notes: form.value.notes
        }
        await api.createUtilityRecord(data)
        uni.hideLoading()
        uni.showToast({ title: '保存成功', icon: 'success' })
        
        form.value.current_reading = ''
        form.value.notes = ''
        images.value = []
        loadRecords()
      } catch (e) {
        uni.hideLoading()
        uni.showToast({ title: '保存失败', icon: 'none' })
        console.error(e)
      }
    }

    onShow(() => {
      loadProperties()
    })

    onMounted(() => {
      loadProperties()
    })

    return {
      properties,
      selectedProperty,
      propertyIndex,
      type,
      types,
      records,
      form,
      images,
      calculatedUsage,
      calculatedAmount,
      currentStats,
      loadProperties,
      loadRecords,
      onPropertyChange,
      onDateChange,
      chooseImage,
      removeImage,
      submit,
      formatMoney,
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
}

.property-picker {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 80rpx;
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 0 20rpx;
  font-size: 28rpx;

  .placeholder {
    color: #999;
  }

  .picker-arrow {
    color: #ccc;
    font-size: 36rpx;
  }
}

.type-tabs {
  display: flex;
  background: #fff;
  padding: 0 20rpx 20rpx;
  gap: 15rpx;
}

.type-tab {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 20rpx;
  background: #f5f5f5;
  border-radius: 16rpx;
  transition: all 0.3s;

  &.active {
    background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
    
    .tab-text {
      color: #fff;
    }
  }

  .tab-icon {
    font-size: 40rpx;
    margin-bottom: 8rpx;
  }

  .tab-text {
    font-size: 26rpx;
    color: #666;
    font-weight: 500;
  }
}

.stats-card {
  margin: 20rpx;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}

.stats-row {
  display: flex;
  justify-content: space-around;
}

.stat-item {
  text-align: center;

  .stat-value {
    display: block;
    font-size: 40rpx;
    font-weight: bold;
    color: #e53935;
    margin-bottom: 8rpx;
  }

  .stat-label {
    font-size: 24rpx;
    color: #999;
  }
}

.section-card {
  margin: 20rpx;
}

.section-header {
  margin-bottom: 20rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.input-form {
  .form-row {
    display: flex;
    gap: 20rpx;
    margin-bottom: 20rpx;

    .flex-1 {
      flex: 1;
    }
  }

  .form-item {
    margin-bottom: 20rpx;
  }

  .form-label {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 10rpx;
  }

  .form-input {
    width: 100%;
    height: 80rpx;
    background: #f8f8f8;
    border-radius: 12rpx;
    padding: 0 20rpx;
    font-size: 28rpx;
    box-sizing: border-box;
  }

  .picker-input {
    width: 100%;
    height: 80rpx;
    background: #f8f8f8;
    border-radius: 12rpx;
    padding: 0 20rpx;
    font-size: 28rpx;
    box-sizing: border-box;
    display: flex;
    align-items: center;
    justify-content: space-between;

    .picker-arrow {
      color: #ccc;
      font-size: 36rpx;
    }
  }

  .submit-btn {
    width: 100%;
    height: 90rpx;
    line-height: 90rpx;
    background: linear-gradient(135deg, #e53935 0%, #c62828 100%);
    color: #fff;
    font-size: 30rpx;
    font-weight: bold;
    border-radius: 45rpx;
    border: none;
    margin-top: 10rpx;
  }
}

.upload-area {
  display: flex;
  gap: 15rpx;
  flex-wrap: wrap;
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
  font-size: 50rpx;
  color: #ccc;
  margin-bottom: 5rpx;
}

.upload-text {
  font-size: 24rpx;
  color: #999;
}

.record-list {
  .record-item {
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f5f5f5;
    
    &:last-child {
      border-bottom: none;
    }
  }

  .record-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 10rpx;
  }

  .record-date {
    font-size: 28rpx;
    color: #333;
    font-weight: 500;
  }

  .record-amount {
    font-size: 32rpx;
    font-weight: bold;
    color: #e53935;
  }

  .record-detail {
    display: flex;
    flex-wrap: wrap;
    gap: 20rpx;
  }

  .detail-item {
    font-size: 24rpx;
    color: #999;
    padding: 4rpx 12rpx;
    background: #f5f5f5;
    border-radius: 8rpx;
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
  }
}
</style>
