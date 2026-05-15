<template>
  <view class="login-container">
    <view class="logo-section">
      <view class="logo-icon">🎓</view>
      <text class="app-title">研究生招生系统</text>
      <text class="app-subtitle">Graduate Admission System</text>
    </view>
    
    <view class="form-section">
      <view class="form-item">
        <text class="label">用户名</text>
        <input class="input" v-model="form.username" placeholder="请输入用户名" />
      </view>
      <view class="form-item">
        <text class="label">密码</text>
        <input class="input" v-model="form.password" type="password" placeholder="请输入密码" />
      </view>
      
      <button class="login-btn" @click="handleLogin" :loading="loading">
        登录
      </button>
      
      <view class="test-accounts">
        <text class="test-title">测试账号：</text>
        <text class="test-item">学生：student1 / 123456</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, reactive } from 'vue'
import request from '../../utils/request.js'

const loading = ref(false)
const form = reactive({
  username: '',
  password: ''
})

const handleLogin = async () => {
  if (!form.username || !form.password) {
    uni.showToast({
      title: '请输入用户名和密码',
      icon: 'none'
    })
    return
  }
  
  loading.value = true
  
  try {
    const res = await request.post('/auth/login', form)
    if (res.access_token) {
      uni.setStorageSync('token', res.access_token)
      uni.setStorageSync('userInfo', JSON.stringify(res.user))
      uni.showToast({
        title: '登录成功',
        icon: 'success'
      })
      setTimeout(() => {
        uni.switchTab({
          url: '/pages/index/index'
        })
      }, 1000)
    }
  } catch (e) {
    console.error('登录失败:', e)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 100rpx 60rpx;
}

.logo-section {
  text-align: center;
  margin-bottom: 100rpx;
}

.logo-icon {
  font-size: 120rpx;
  margin-bottom: 30rpx;
}

.app-title {
  display: block;
  font-size: 44rpx;
  font-weight: bold;
  color: white;
  margin-bottom: 10rpx;
}

.app-subtitle {
  display: block;
  font-size: 24rpx;
  color: rgba(255,255,255,0.8);
}

.form-section {
  background: white;
  border-radius: 24rpx;
  padding: 60rpx 40rpx;
}

.form-item {
  margin-bottom: 40rpx;
}

.label {
  display: block;
  font-size: 28rpx;
  color: #333;
  margin-bottom: 16rpx;
  font-weight: 500;
}

.input {
  width: 100%;
  height: 88rpx;
  border: 2rpx solid #e5e5e5;
  border-radius: 12rpx;
  padding: 0 24rpx;
  font-size: 28rpx;
  box-sizing: border-box;
}

.input:focus {
  border-color: #409EFF;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 44rpx;
  font-size: 32rpx;
  font-weight: 500;
  margin-top: 20rpx;
}

.test-accounts {
  margin-top: 60rpx;
  text-align: center;
}

.test-title {
  display: block;
  font-size: 24rpx;
  color: #999;
  margin-bottom: 10rpx;
}

.test-item {
  display: block;
  font-size: 22rpx;
  color: #bbb;
  line-height: 1.6;
}
</style>
