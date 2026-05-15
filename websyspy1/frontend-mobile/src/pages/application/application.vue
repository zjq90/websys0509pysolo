<template>
  <view class="container">
    <view class="status-card" v-if="applicationStatus">
      <view class="status-header">
        <text class="status-icon">✅</text>
        <view class="status-info">
          <text class="status-title">您已提交报名申请</text>
          <text class="status-text">{{ applicationStatus }}</text>
        </view>
      </view>
    </view>

    <view class="form-card" v-if="!applicationStatus">
      <view class="form-title">报名信息</view>
      
      <view class="form-item">
        <text class="label">报考专业 <text class="required">*</text></text>
        <picker class="picker" :value="majorIndex" :range="majors" @change="onMajorChange">
          <view class="picker-text">{{ majors[majorIndex] || '请选择专业' }}</view>
        </picker>
      </view>

      <view class="form-item">
        <text class="label">报考类型 <text class="required">*</text></text>
        <picker class="picker" :value="typeIndex" :range="types" @change="onTypeChange">
          <view class="picker-text">{{ types[typeIndex] || '请选择类型' }}</view>
        </picker>
      </view>

      <view class="form-item">
        <text class="label">姓名 <text class="required">*</text></text>
        <input class="input" v-model="form.name" placeholder="请输入姓名" />
      </view>

      <view class="form-item">
        <text class="label">身份证号 <text class="required">*</text></text>
        <input class="input" v-model="form.idCard" placeholder="请输入身份证号" maxlength="18" />
      </view>

      <view class="form-item">
        <text class="label">手机号 <text class="required">*</text></text>
        <input class="input" v-model="form.phone" placeholder="请输入手机号" type="number" maxlength="11" />
      </view>

      <view class="form-item">
        <text class="label">本科院校 <text class="required">*</text></text>
        <input class="input" v-model="form.school" placeholder="请输入本科院校" />
      </view>

      <view class="form-item">
        <text class="label">本科专业 <text class="required">*</text></text>
        <input class="input" v-model="form.major" placeholder="请输入本科专业" />
      </view>

      <view class="form-item">
        <text class="label">备注</text>
        <textarea class="textarea" v-model="form.remark" placeholder="请输入备注信息（选填）" />
      </view>

      <button class="submit-btn" @click="submitApplication" :loading="loading">
        提交报名
      </button>
    </view>
  </view>
</template>

<script setup>
import { ref, reactive } from 'vue'

const loading = ref(false)
const applicationStatus = ref('')
const majorIndex = ref(-1)
const typeIndex = ref(-1)

const majors = ['计算机科学与技术', '软件工程', '人工智能', '电子与通信工程', '数学', '物理学']
const types = ['硕士研究生', '博士研究生']

const form = reactive({
  name: '',
  idCard: '',
  phone: '',
  school: '',
  major: '',
  remark: ''
})

const onMajorChange = (e) => {
  majorIndex.value = e.detail.value
}

const onTypeChange = (e) => {
  typeIndex.value = e.detail.value
}

const submitApplication = () => {
  if (majorIndex.value === -1) {
    uni.showToast({ title: '请选择报考专业', icon: 'none' })
    return
  }
  if (typeIndex.value === -1) {
    uni.showToast({ title: '请选择报考类型', icon: 'none' })
    return
  }
  if (!form.name) {
    uni.showToast({ title: '请输入姓名', icon: 'none' })
    return
  }
  if (!form.idCard || form.idCard.length !== 18) {
    uni.showToast({ title: '请输入正确的身份证号', icon: 'none' })
    return
  }
  if (!form.phone || form.phone.length !== 11) {
    uni.showToast({ title: '请输入正确的手机号', icon: 'none' })
    return
  }
  if (!form.school) {
    uni.showToast({ title: '请输入本科院校', icon: 'none' })
    return
  }
  if (!form.major) {
    uni.showToast({ title: '请输入本科专业', icon: 'none' })
    return
  }

  loading.value = true
  setTimeout(() => {
    loading.value = false
    applicationStatus.value = '审核中'
    uni.showToast({ title: '报名提交成功', icon: 'success' })
  }, 1500)
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  padding-bottom: 40rpx;
  min-height: 100vh;
}

.status-card {
  background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%);
  border-radius: 16rpx;
  padding: 40rpx;
  margin-bottom: 30rpx;
  border: 2rpx solid #bae6fd;
}

.status-header {
  display: flex;
  align-items: center;
}

.status-icon {
  font-size: 60rpx;
  margin-right: 24rpx;
}

.status-info {
  flex: 1;
}

.status-title {
  display: block;
  font-size: 30rpx;
  font-weight: bold;
  color: #0369a1;
  margin-bottom: 8rpx;
}

.status-text {
  font-size: 26rpx;
  color: #0284c7;
}

.form-card {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.form-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 40rpx;
  text-align: center;
}

.form-item {
  margin-bottom: 30rpx;
}

.label {
  display: block;
  font-size: 28rpx;
  color: #333;
  margin-bottom: 16rpx;
}

.required {
  color: #f56c6c;
}

.input, .textarea {
  width: 100%;
  min-height: 80rpx;
  border: 2rpx solid #e5e7eb;
  border-radius: 12rpx;
  padding: 20rpx 24rpx;
  font-size: 28rpx;
  box-sizing: border-box;
  background: #fafafa;
}

.input:focus, .textarea:focus {
  border-color: #409EFF;
  background: white;
}

.textarea {
  min-height: 160rpx;
}

.picker {
  width: 100%;
  min-height: 80rpx;
  border: 2rpx solid #e5e7eb;
  border-radius: 12rpx;
  padding: 20rpx 24rpx;
  box-sizing: border-box;
  background: #fafafa;
}

.picker-text {
  font-size: 28rpx;
  color: #333;
}

.submit-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 44rpx;
  font-size: 32rpx;
  font-weight: 500;
  margin-top: 40rpx;
}
</style>
