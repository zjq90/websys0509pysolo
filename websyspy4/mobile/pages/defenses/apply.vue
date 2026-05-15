<template>
  <view class="container">
    <view class="form-card">
      <view class="form-title">答辩申请</view>
      
      <view class="form-item">
        <view class="label">答辩类型</view>
        <picker mode="selector" :range="defenseTypes" @change="onTypeChange">
          <view class="picker">
            {{ defenseTypes[formData.defense_type] || '请选择' }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <view class="label">论文题目</view>
        <input 
          class="input" 
          v-model="formData.thesis_title" 
          placeholder="请输入论文题目"
        />
      </view>
      
      <view class="form-item">
        <view class="label">论文摘要</view>
        <textarea 
          class="textarea" 
          v-model="formData.thesis_abstract" 
          placeholder="请输入论文摘要..."
          :maxlength="1000"
        />
        <view class="char-count">{{ formData.thesis_abstract.length }}/1000</view>
      </view>
      
      <view class="form-item">
        <view class="label">申请日期</view>
        <picker mode="date" @change="onDateChange">
          <view class="picker">
            {{ formData.application_date || '请选择' }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="tips-section">
        <view class="tips-title">温馨提示</view>
        <view class="tips-list">
          <view class="tips-item">• 预答辩需提前2周申请</view>
          <view class="tips-item">• 正式答辩需提前1个月申请</view>
          <view class="tips-item">• 需导师审核通过后方可参加答辩</view>
        </view>
      </view>
      
      <button class="btn-submit" @click="handleSubmit" :disabled="!canSubmit">
        提交申请
      </button>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      defenseTypes: ['预答辩', '正式答辩'],
      formData: {
        defense_type: 0,
        thesis_title: '',
        thesis_abstract: '',
        application_date: ''
      }
    }
  },
  computed: {
    canSubmit() {
      return this.formData.thesis_title.trim() && 
             this.formData.thesis_abstract.trim() && 
             this.formData.application_date
    }
  },
  methods: {
    onTypeChange(e) {
      this.formData.defense_type = parseInt(e.detail.value)
    },
    onDateChange(e) {
      this.formData.application_date = e.detail.value
    },
    async handleSubmit() {
      if (!this.canSubmit) {
        uni.showToast({ title: '请完善所有信息', icon: 'none' })
        return
      }
      
      try {
        uni.showLoading({ title: '提交中...' })
        await request({
          url: '/defenses',
          method: 'POST',
          data: {
            defense_type: this.formData.defense_type === 0 ? 'pre' : 'final',
            thesis_title: this.formData.thesis_title,
            thesis_abstract: this.formData.thesis_abstract,
            application_date: this.formData.application_date
          }
        })
        uni.hideLoading()
        uni.showToast({ title: '提交成功', icon: 'success' })
        setTimeout(() => {
          uni.navigateBack()
        }, 1500)
      } catch (err) {
        uni.hideLoading()
        uni.showToast({ title: err.message || '提交失败', icon: 'none' })
      }
    }
  }
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.form-card {
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
}

.form-title {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
  text-align: center;
  margin-bottom: 40rpx;
}

.form-item {
  margin-bottom: 30rpx;
}

.label {
  font-size: 28rpx;
  color: #333;
  margin-bottom: 15rpx;
}

.input, .picker {
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 25rpx;
  font-size: 28rpx;
  color: #333;
}

.picker {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.arrow {
  font-size: 24rpx;
  color: #999;
}

.textarea {
  width: 100%;
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 25rpx;
  font-size: 28rpx;
  color: #333;
  min-height: 200rpx;
  box-sizing: border-box;
}

.char-count {
  text-align: right;
  font-size: 24rpx;
  color: #999;
  margin-top: 10rpx;
}

.tips-section {
  background: #f0f9ff;
  border-radius: 12rpx;
  padding: 25rpx;
  margin-bottom: 40rpx;
}

.tips-title {
  font-size: 26rpx;
  font-weight: 600;
  color: #0369a1;
  margin-bottom: 15rpx;
}

.tips-list {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.tips-item {
  font-size: 24rpx;
  color: #0c4a6e;
  line-height: 1.5;
}

.btn-submit {
  width: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 50rpx;
  padding: 25rpx 0;
  font-size: 30rpx;
  font-weight: 600;
}

.btn-submit[disabled] {
  background: #ccc;
}
</style>
