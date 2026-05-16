<template>
  <view class="login-container">
    <view class="login-header">
      <view class="logo">🎓</view>
      <text class="title">研究生管理系统</text>
      <text class="subtitle">学业预警管理平台</text>
    </view>
    
    <view class="login-form">
      <view class="form-item">
        <text class="label">用户名</text>
        <input 
          class="input" 
          v-model="form.username" 
          placeholder="请输入用户名"
        />
      </view>
      
      <view class="form-item">
        <text class="label">密码</text>
        <input 
          class="input" 
          v-model="form.password" 
          type="password" 
          placeholder="请输入密码"
        />
      </view>
      
      <button class="login-btn" @click="handleLogin" :loading="loading">
        登录
      </button>
    </view>
    
    <view class="login-tips">
      <text>管理员账号：admin / admin123</text>
      <text>学生账号：student1 / student123</text>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const form = ref({
  username: '',
  password: ''
})
const loading = ref(false)

const handleLogin = () => {
  if (!form.value.username || !form.value.password) {
    uni.showToast({
      title: '请输入用户名和密码',
      icon: 'none'
    })
    return
  }
  
  loading.value = true
  
  setTimeout(() => {
    loading.value = false
    uni.setStorageSync('token', 'mock-token')
    uni.setStorageSync('user', JSON.stringify({
      username: form.value.username,
      name: form.value.username === 'admin' ? '管理员' : '张三',
      role: form.value.username === 'admin' ? 'admin' : 'student'
    }))
    
    uni.switchTab({
      url: '/pages/index/index'
    })
  }, 1000)
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  padding: 100rpx 60rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.login-header {
  text-align: center;
  margin-bottom: 100rpx;
}

.logo {
  font-size: 120rpx;
  margin-bottom: 20rpx;
}

.title {
  display: block;
  font-size: 48rpx;
  font-weight: bold;
  color: #fff;
  margin-bottom: 16rpx;
}

.subtitle {
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.8);
}

.login-form {
  background: #fff;
  border-radius: 20rpx;
  padding: 60rpx 40rpx;
  box-shadow: 0 10rpx 40rpx rgba(0, 0, 0, 0.1);
}

.form-item {
  margin-bottom: 40rpx;
}

.label {
  display: block;
  font-size: 28rpx;
  color: #666;
  margin-bottom: 16rpx;
}

.input {
  width: 100%;
  height: 88rpx;
  line-height: 88rpx;
  padding: 0 24rpx;
  border: 2rpx solid #e5e5e5;
  border-radius: 12rpx;
  font-size: 28rpx;
  box-sizing: border-box;
}

.input:focus {
  border-color: #667eea;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  line-height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border-radius: 12rpx;
  font-size: 32rpx;
  font-weight: bold;
  border: none;
  margin-top: 20rpx;
}

.login-btn:active {
  opacity: 0.9;
}

.login-tips {
  margin-top: 60rpx;
  text-align: center;
}

.login-tips text {
  display: block;
  color: rgba(255, 255, 255, 0.8);
  font-size: 24rpx;
  line-height: 40rpx;
}
</style>
