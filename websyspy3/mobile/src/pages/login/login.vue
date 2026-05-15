<template>
  <view class="login-container">
    <view class="logo-section">
      <view class="logo-icon">🎓</view>
      <text class="logo-title">研究生管理系统</text>
      <text class="logo-subtitle">Graduate Management System</text>
    </view>
    
    <view class="form-section">
      <view class="form-item">
        <text class="label">用户名</text>
        <input 
          class="input" 
          v-model="form.username" 
          placeholder="请输入用户名"
          placeholder-class="placeholder"
        />
      </view>
      
      <view class="form-item">
        <text class="label">密码</text>
        <input 
          class="input" 
          v-model="form.password" 
          type="password"
          placeholder="请输入密码"
          placeholder-class="placeholder"
        />
      </view>
      
      <button class="login-btn" @click="handleLogin" :loading="loading">
        {{ loading ? '登录中...' : '登 录' }}
      </button>
    </view>
    
    <view class="test-accounts">
      <text class="test-title">测试账号：</text>
      <view class="account-item" v-for="item in testAccounts" :key="item.role">
        <text class="account-role">{{ item.desc }}：</text>
        <text class="account-info">{{ item.username }} / {{ item.password }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'
import { useStore } from 'vuex'
import { api } from '@/utils/request.js'

const store = useStore()
const loading = ref(false)
const form = ref({
  username: '',
  password: ''
})

const testAccounts = [
  { role: 'admin', desc: '管理员', username: 'admin', password: '123456' },
  { role: 'student', desc: '学生', username: 'zhangsan', password: '123456' },
  { role: 'teacher', desc: '导师', username: 'teacher1', password: '123456' }
]

const handleLogin = async () => {
  if (!form.value.username || !form.value.password) {
    uni.showToast({
      title: '请输入用户名和密码',
      icon: 'none'
    })
    return
  }
  
  loading.value = true
  try {
    const res = await api.login(form.value)
    store.dispatch('login', {
      token: res.access_token,
      userInfo: res.user
    })
    
    uni.showToast({
      title: '登录成功',
      icon: 'success'
    })
    
    setTimeout(() => {
      uni.switchTab({
        url: '/pages/index/index'
      })
    }, 1000)
  } catch (error) {
    console.error('登录失败:', error)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  padding: 80rpx 60rpx;
  background: linear-gradient(180deg, #409EFF 0%, #67C23A 100%);
}

.logo-section {
  text-align: center;
  margin-bottom: 100rpx;
  padding-top: 60rpx;
}

.logo-icon {
  font-size: 120rpx;
  display: block;
  margin-bottom: 30rpx;
}

.logo-title {
  font-size: 48rpx;
  font-weight: bold;
  color: #fff;
  display: block;
  margin-bottom: 10rpx;
}

.logo-subtitle {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.8);
}

.form-section {
  background: #fff;
  border-radius: 24rpx;
  padding: 60rpx 40rpx;
  box-shadow: 0 8rpx 32rpx rgba(0, 0, 0, 0.1);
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
  padding: 0 24rpx;
  border: 2rpx solid #e5e5e5;
  border-radius: 12rpx;
  font-size: 30rpx;
  box-sizing: border-box;
}

.input:focus {
  border-color: #409EFF;
}

.placeholder {
  color: #999;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  color: #fff;
  border: none;
  border-radius: 50rpx;
  font-size: 32rpx;
  font-weight: 500;
  margin-top: 20rpx;
}

.login-btn:active {
  opacity: 0.8;
}

.test-accounts {
  margin-top: 60rpx;
  padding: 30rpx;
  background: rgba(255, 255, 255, 0.15);
  border-radius: 16rpx;
}

.test-title {
  font-size: 26rpx;
  color: #fff;
  font-weight: 500;
  display: block;
  margin-bottom: 20rpx;
}

.account-item {
  margin-bottom: 12rpx;
  font-size: 24rpx;
}

.account-role {
  color: rgba(255, 255, 255, 0.9);
}

.account-info {
  color: #fff;
  font-weight: 500;
}
</style>
