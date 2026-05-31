<template>
  <view class="page">
    <view class="form-card">
      <view class="form-item">
        <text class="form-label"><text class="required">*</text> 房源地址</text>
        <input class="form-input" v-model="form.address" placeholder="请输入详细地址" />
      </view>

      <view class="form-item">
        <text class="form-label"><text class="required">*</text> 所属区域</text>
        <input class="form-input" v-model="form.district" placeholder="如：朝阳区" />
      </view>

      <view class="form-row">
        <view class="form-item flex-1">
          <text class="form-label"><text class="required">*</text> 户型</text>
          <input class="form-input" v-model="form.house_type" placeholder="如：2室1厅" />
        </view>
        <view class="form-item flex-1">
          <text class="form-label"><text class="required">*</text> 面积(㎡)</text>
          <input class="form-input" type="digit" v-model="form.area" placeholder="如：80" />
        </view>
      </view>

      <view class="form-row">
        <view class="form-item flex-1">
          <text class="form-label"><text class="required">*</text> 月租金(元)</text>
          <input class="form-input" type="digit" v-model="form.rent_amount" placeholder="如：3000" />
        </view>
        <view class="form-item flex-1">
          <text class="form-label">押金(元)</text>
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

      <view class="form-row">
        <view class="form-item flex-1">
          <text class="form-label">楼栋号</text>
          <input class="form-input" v-model="form.building" placeholder="如：3号楼" />
        </view>
        <view class="form-item flex-1">
          <text class="form-label">房间号</text>
          <input class="form-input" v-model="form.room_number" placeholder="如：501" />
        </view>
      </view>

      <view class="form-item">
        <text class="form-label">家电配置</text>
        <textarea class="form-textarea" v-model="form.appliances" placeholder="如：冰箱、洗衣机、空调" />
      </view>

      <view class="form-item">
        <text class="form-label">备注信息</text>
        <textarea class="form-textarea" v-model="form.notes" placeholder="如：维修记录、特殊约定等" />
      </view>

      <view class="form-item">
        <text class="form-label">房源图片</text>
        <view class="upload-area">
          <view class="upload-item" v-for="(img, index) in images" :key="index">
            <image :src="img" mode="aspectFill" class="upload-img" />
            <view class="upload-delete" @click="removeImage(index)">×</view>
          </view>
          <view class="upload-btn" v-if="images.length < 9" @click="chooseImage">
            <text class="upload-plus">+</text>
            <text class="upload-text">添加图片</text>
          </view>
        </view>
      </view>
    </view>

    <view class="submit-bar">
      <button class="submit-btn" @click="submit">保存房源</button>
    </view>
  </view>
</template>

<script>
import { ref } from 'vue'
import api from '@/utils/api.js'

export default {
  setup() {
    const form = ref({
      address: '',
      district: '',
      house_type: '',
      area: '',
      rent_amount: '',
      deposit: '',
      payment_cycle: 'monthly',
      building: '',
      room_number: '',
      appliances: '',
      notes: ''
    })

    const images = ref([])

    const cycles = [
      { label: '月付', value: 'monthly' },
      { label: '季付', value: 'quarterly' },
      { label: '半年付', value: 'half_yearly' },
      { label: '年付', value: 'yearly' }
    ]

    const chooseImage = () => {
      uni.chooseImage({
        count: 9 - images.value.length,
        success: (res) => {
          images.value = images.value.concat(res.tempFilePaths)
        }
      })
    }

    const removeImage = (index) => {
      images.value.splice(index, 1)
    }

    const uploadImages = async (propertyId) => {
      for (const imgPath of images.value) {
        try {
          await api.uploadImage(propertyId, imgPath)
        } catch (e) {
          console.error('图片上传失败', e)
        }
      }
    }

    const validate = () => {
      if (!form.value.address) {
        uni.showToast({ title: '请输入房源地址', icon: 'none' })
        return false
      }
      if (!form.value.district) {
        uni.showToast({ title: '请输入所属区域', icon: 'none' })
        return false
      }
      if (!form.value.house_type) {
        uni.showToast({ title: '请输入户型', icon: 'none' })
        return false
      }
      if (!form.value.area) {
        uni.showToast({ title: '请输入面积', icon: 'none' })
        return false
      }
      if (!form.value.rent_amount) {
        uni.showToast({ title: '请输入月租金', icon: 'none' })
        return false
      }
      return true
    }

    const submit = async () => {
      if (!validate()) return

      uni.showLoading({ title: '保存中...' })
      try {
        const data = {
          ...form.value,
          area: parseFloat(form.value.area),
          rent_amount: parseFloat(form.value.rent_amount),
          deposit: parseFloat(form.value.deposit) || 0
        }
        const res = await api.createProperty(data)
        
        if (images.value.length > 0) {
          await uploadImages(res.id)
        }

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

    return {
      form,
      images,
      cycles,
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
