<template>
  <view class="page">
    <view class="form-card">
      <view class="form-section">
        <view class="section-title">基本信息</view>
        
        <view class="form-item">
          <text class="form-label"><text class="required">*</text> 姓名</text>
          <input class="form-input" v-model="form.name" placeholder="请输入租客姓名" />
        </view>

        <view class="form-item">
          <text class="form-label"><text class="required">*</text> 手机号码</text>
          <input class="form-input" type="number" v-model="form.phone" placeholder="请输入手机号码" maxlength="11" />
        </view>

        <view class="form-item">
          <text class="form-label">身份证号</text>
          <input class="form-input" v-model="form.id_card" placeholder="请输入身份证号码" />
        </view>

        <view class="form-item">
          <text class="form-label">紧急联系人</text>
          <input class="form-input" v-model="form.emergency_contact" placeholder="请输入紧急联系人姓名" />
        </view>

        <view class="form-item">
          <text class="form-label">紧急联系电话</text>
          <input class="form-input" type="number" v-model="form.emergency_phone" placeholder="请输入紧急联系电话" />
        </view>
      </view>

      <view class="form-section">
        <view class="section-title">合同信息</view>
        
        <view class="form-item">
          <text class="form-label"><text class="required">*</text> 选择房源</text>
          <picker 
            :range="properties" 
            range-key="address" 
            @change="onPropertyChange"
            :value="propertyIndex"
          >
            <view class="picker-input">
              <text v-if="selectedProperty">{{ selectedProperty.address }}</text>
              <text v-else class="placeholder">请选择房源</text>
              <text class="picker-arrow">›</text>
            </view>
          </picker>
        </view>

        <view class="form-row">
          <view class="form-item flex-1">
            <text class="form-label"><text class="required">*</text> 入住日期</text>
            <picker mode="date" :value="form.start_date" @change="onStartDateChange">
              <view class="picker-input">
                <text v-if="form.start_date">{{ form.start_date }}</text>
                <text v-else class="placeholder">请选择日期</text>
                <text class="picker-arrow">›</text>
              </view>
            </picker>
          </view>
          <view class="form-item flex-1">
            <text class="form-label"><text class="required">*</text> 退租日期</text>
            <picker mode="date" :value="form.end_date" @change="onEndDateChange">
              <view class="picker-input">
                <text v-if="form.end_date">{{ form.end_date }}</text>
                <text v-else class="placeholder">请选择日期</text>
                <text class="picker-arrow">›</text>
              </view>
            </picker>
          </view>
        </view>

        <view class="form-row">
          <view class="form-item flex-1">
            <text class="form-label"><text class="required">*</text> 月租金(元)</text>
            <input class="form-input" type="digit" v-model="form.rent_amount" placeholder="如：3000" />
          </view>
          <view class="form-item flex-1">
            <text class="form-label"><text class="required">*</text> 押金(元)</text>
            <input class="form-input" type="digit" v-model="form.deposit" placeholder="如：3000" />
          </view>
        </view>

        <view class="form-item">
          <text class="form-label"><text class="required">*</text> 付款周期</text>
          <view class="cycle-options">
            <view 
              class="cycle-option" 
              :class="{ active: form.payment_cycle === cycle.value }"
              v-for="cycle in cycles" 
              :key="cycle.value"
              @click="form.payment_cycle = cycle.value"
            >
              {{ cycle.label }}
            </view>
          </view>
        </view>

        <view class="form-item">
          <text class="form-label">年涨幅(%)</text>
          <input class="form-input" type="digit" v-model="form.rent_increase_rate" placeholder="如：5" />
        </view>

        <view class="form-item">
          <text class="form-label">附加费用</text>
          <view class="fee-list">
            <view class="fee-item" v-for="(fee, index) in additionalFees" :key="index">
              <input class="fee-name" v-model="fee.name" placeholder="费用名称" />
              <input class="fee-amount" type="digit" v-model="fee.amount" placeholder="金额" />
              <text class="fee-delete" @click="removeFee(index)">×</text>
            </view>
            <view class="fee-add" @click="addFee">
              <text class="fee-add-icon">+</text>
              <text class="fee-add-text">添加费用</text>
            </view>
          </view>
        </view>

        <view class="form-item">
          <text class="form-label">收款日</text>
          <picker :range="dayOptions" @change="onPaymentDayChange" :value="paymentDayIndex">
            <view class="picker-input">
              <text>每月{{ form.payment_day || 1 }}号</text>
              <text class="picker-arrow">›</text>
            </view>
          </picker>
        </view>

        <view class="form-item">
          <text class="form-label">合同照片</text>
          <view class="upload-area">
            <view class="upload-item" v-for="(img, index) in contractImages" :key="index">
              <image :src="img" mode="aspectFill" class="upload-img" />
              <view class="upload-delete" @click="removeContractImage(index)">×</view>
            </view>
            <view class="upload-btn" v-if="contractImages.length < 5" @click="chooseContractImage">
              <text class="upload-plus">+</text>
              <text class="upload-text">上传合同</text>
            </view>
          </view>
        </view>

        <view class="form-item">
          <text class="form-label">备注</text>
          <textarea class="form-textarea" v-model="form.notes" placeholder="其他约定事项..." />
        </view>
      </view>
    </view>

    <view class="submit-bar">
      <button class="submit-btn" @click="submit">保存租客</button>
    </view>
  </view>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import api from '@/utils/api.js'

export default {
  setup() {
    const form = ref({
      name: '',
      phone: '',
      id_card: '',
      emergency_contact: '',
      emergency_phone: '',
      start_date: '',
      end_date: '',
      rent_amount: '',
      deposit: '',
      payment_cycle: 'monthly',
      rent_increase_rate: '',
      payment_day: 1,
      notes: ''
    })

    const properties = ref([])
    const selectedProperty = ref(null)
    const propertyIndex = ref(-1)
    const paymentDayIndex = ref(0)
    const additionalFees = ref([])
    const contractImages = ref([])
    const preSelectedPropertyId = ref(null)

    const cycles = [
      { label: '月付', value: 'monthly' },
      { label: '季付', value: 'quarterly' },
      { label: '半年付', value: 'half_yearly' },
      { label: '年付', value: 'yearly' }
    ]

    const dayOptions = Array.from({ length: 28 }, (_, i) => `${i + 1}号`)

    const loadProperties = async () => {
      try {
        const res = await api.getProperties({ status: 'vacant' })
        properties.value = res
        if (preSelectedPropertyId.value) {
          const idx = res.findIndex(p => p.id === parseInt(preSelectedPropertyId.value))
          if (idx >= 0) {
            propertyIndex.value = idx
            selectedProperty.value = res[idx]
            form.value.rent_amount = res[idx].rent_amount
            form.value.deposit = res[idx].deposit
            form.value.payment_cycle = res[idx].payment_cycle
          }
        }
      } catch (e) {
        console.error('加载房源失败', e)
      }
    }

    const onPropertyChange = (e) => {
      propertyIndex.value = e.detail.value
      selectedProperty.value = properties.value[e.detail.value]
      if (selectedProperty.value) {
        form.value.rent_amount = selectedProperty.value.rent_amount
        form.value.deposit = selectedProperty.value.deposit
        form.value.payment_cycle = selectedProperty.value.payment_cycle
      }
    }

    const onStartDateChange = (e) => {
      form.value.start_date = e.detail.value
    }

    const onEndDateChange = (e) => {
      form.value.end_date = e.detail.value
    }

    const onPaymentDayChange = (e) => {
      paymentDayIndex.value = e.detail.value
      form.value.payment_day = parseInt(dayOptions[e.detail.value])
    }

    const addFee = () => {
      additionalFees.value.push({ name: '', amount: '' })
    }

    const removeFee = (index) => {
      additionalFees.value.splice(index, 1)
    }

    const chooseContractImage = () => {
      uni.chooseImage({
        count: 5 - contractImages.value.length,
        success: (res) => {
          contractImages.value = contractImages.value.concat(res.tempFilePaths)
        }
      })
    }

    const removeContractImage = (index) => {
      contractImages.value.splice(index, 1)
    }

    const validate = () => {
      if (!form.value.name) {
        uni.showToast({ title: '请输入姓名', icon: 'none' })
        return false
      }
      if (!form.value.phone) {
        uni.showToast({ title: '请输入手机号码', icon: 'none' })
        return false
      }
      if (!selectedProperty.value) {
        uni.showToast({ title: '请选择房源', icon: 'none' })
        return false
      }
      if (!form.value.start_date) {
        uni.showToast({ title: '请选择入住日期', icon: 'none' })
        return false
      }
      if (!form.value.end_date) {
        uni.showToast({ title: '请选择退租日期', icon: 'none' })
        return false
      }
      if (!form.value.rent_amount) {
        uni.showToast({ title: '请输入月租金', icon: 'none' })
        return false
      }
      if (!form.value.deposit) {
        uni.showToast({ title: '请输入押金', icon: 'none' })
        return false
      }
      return true
    }

    const submit = async () => {
      if (!validate()) return

      uni.showLoading({ title: '保存中...' })
      try {
        const tenantData = {
          name: form.value.name,
          phone: form.value.phone,
          id_card: form.value.id_card,
          emergency_contact: form.value.emergency_contact,
          emergency_phone: form.value.emergency_phone
        }
        const tenantRes = await api.createTenant(tenantData)

        const contractData = {
          tenant_id: tenantRes.id,
          property_id: selectedProperty.value.id,
          start_date: form.value.start_date,
          end_date: form.value.end_date,
          rent_amount: parseFloat(form.value.rent_amount),
          deposit: parseFloat(form.value.deposit),
          payment_cycle: form.value.payment_cycle,
          rent_increase_rate: form.value.rent_increase_rate ? parseFloat(form.value.rent_increase_rate) : 0,
          payment_day: form.value.payment_day,
          additional_fees: additionalFees.value.filter(f => f.name && f.amount).map(f => ({
            name: f.name,
            amount: parseFloat(f.amount)
          })),
          notes: form.value.notes
        }
        await api.createContract(contractData)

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
      const pages = getCurrentPages()
      const currentPage = pages[pages.length - 1]
      if (currentPage.options.property_id) {
        preSelectedPropertyId.value = currentPage.options.property_id
      }
      loadProperties()
    })

    return {
      form,
      properties,
      selectedProperty,
      propertyIndex,
      paymentDayIndex,
      additionalFees,
      contractImages,
      cycles,
      dayOptions,
      onPropertyChange,
      onStartDateChange,
      onEndDateChange,
      onPaymentDayChange,
      addFee,
      removeFee,
      chooseContractImage,
      removeContractImage,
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
  overflow: hidden;
}

.form-section {
  padding: 30rpx;
  border-bottom: 16rpx solid #f5f5f5;

  &:last-child {
    border-bottom: none;
  }
}

.section-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
  padding-left: 15rpx;
  border-left: 6rpx solid #e53935;
}

.form-item {
  padding: 20rpx 0;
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

.cycle-options {
  display: flex;
  gap: 20rpx;
  flex-wrap: wrap;
}

.cycle-option {
  padding: 15rpx 35rpx;
  border: 2rpx solid #e0e0e0;
  border-radius: 40rpx;
  font-size: 28rpx;
  color: #666;
  background: #fafafa;

  &.active {
    border-color: #e53935;
    background: #ffebee;
    color: #e53935;
    font-weight: 500;
  }
}

.fee-list {
  margin-top: 10rpx;
}

.fee-item {
  display: flex;
  gap: 15rpx;
  margin-bottom: 15rpx;
  align-items: center;

  .fee-name {
    flex: 1;
    height: 70rpx;
    font-size: 28rpx;
    background: #f8f8f8;
    border-radius: 8rpx;
    padding: 0 15rpx;
  }

  .fee-amount {
    width: 180rpx;
    height: 70rpx;
    font-size: 28rpx;
    background: #f8f8f8;
    border-radius: 8rpx;
    padding: 0 15rpx;
  }

  .fee-delete {
    width: 50rpx;
    height: 50rpx;
    line-height: 50rpx;
    text-align: center;
    color: #e53935;
    font-size: 36rpx;
    background: #ffebee;
    border-radius: 50%;
  }
}

.fee-add {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10rpx;
  height: 70rpx;
  border: 2rpx dashed #ccc;
  border-radius: 8rpx;
  background: #fafafa;

  .fee-add-icon {
    font-size: 32rpx;
    color: #ccc;
  }

  .fee-add-text {
    font-size: 26rpx;
    color: #999;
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
