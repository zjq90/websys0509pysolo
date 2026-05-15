<template>
  <view class="container">
    <view class="form-card">
      <view class="form-title">导师申请</view>
      
      <view class="form-item">
        <view class="label">选择批次</view>
        <picker mode="selector" :range="schedules" range-key="name" @change="onScheduleChange">
          <view class="picker">
            {{ selectedSchedule?.name || '请选择' }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <view class="label">选择导师</view>
        <picker mode="selector" :range="supervisors" range-key="name" @change="onSupervisorChange">
          <view class="picker">
            {{ selectedSupervisor?.name || '请选择' }}
            <text class="arrow">▼</text>
          </view>
        </picker>
      </view>
      
      <view class="form-item">
        <view class="label">申请理由</view>
        <textarea 
          class="textarea" 
          v-model="formData.reason" 
          placeholder="请输入申请理由，描述您的研究兴趣和目标..."
          :maxlength="500"
        />
        <view class="char-count">{{ formData.reason.length }}/500</view>
      </view>
      
      <view class="tips-section">
        <view class="tips-title">温馨提示</view>
        <view class="tips-list">
          <view class="tips-item">• 请认真填写申请理由，这将影响导师的选择</view>
          <view class="tips-item">• 提交后需等待导师审核和学院审核</view>
          <view class="tips-item">• 每个批次只能申请一位导师</view>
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
      schedules: [],
      supervisors: [],
      selectedSchedule: null,
      selectedSupervisor: null,
      formData: {
        reason: ''
      }
    }
  },
  onLoad(options) {
    this.fetchSchedules()
    this.fetchSupervisors()
  },
  computed: {
    canSubmit() {
      return this.selectedSchedule && this.selectedSupervisor && this.formData.reason.trim()
    }
  },
  methods: {
    async fetchSchedules() {
      try {
        const res = await request({
          url: '/selection/schedules',
          method: 'GET'
        })
        this.schedules = res.filter(item => item.is_active)
      } catch (err) {
        console.error(err)
      }
    },
    async fetchSupervisors() {
      try {
        const res = await request({
          url: '/supervisors',
          method: 'GET'
        })
        this.supervisors = res.map(item => ({
          ...item,
          name: item.user?.real_name
        }))
      } catch (err) {
        console.error(err)
      }
    },
    onScheduleChange(e) {
      this.selectedSchedule = this.schedules[e.detail.value]
    },
    onSupervisorChange(e) {
      this.selectedSupervisor = this.supervisors[e.detail.value]
    },
    async handleSubmit() {
      if (!this.canSubmit) {
        uni.showToast({ title: '请完善所有信息', icon: 'none' })
        return
      }
      
      try {
        uni.showLoading({ title: '提交中...' })
        await request({
          url: '/selection/applications',
          method: 'POST',
          data: {
            schedule_id: this.selectedSchedule.id,
            supervisor_id: this.selectedSupervisor.id,
            reason: this.formData.reason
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

.picker {
  background: #f8f8f8;
  border-radius: 12rpx;
  padding: 25rpx;
  font-size: 28rpx;
  color: #333;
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
