<template>
  <view class="login-container">
    <view class="login-header">
      <view class="logo">🎓</view>
      <text class="title">研究生学位管理系统</text>
      <text class="subtitle">Graduate Degree Management System</text>
    </view>
    
    <view class="login-form">
      <view class="form-item">
        <view class="input-wrapper">
          <text class="input-icon">👤</text>
          <input 
            v-model="username" 
            placeholder="请输入用户名" 
            type="text"
            placeholder-class="placeholder"
          />
        </view>
      </view>
      
      <view class="form-item">
        <view class="input-wrapper">
          <text class="input-icon">🔒</text>
          <input 
            v-model="password" 
            placeholder="请输入密码" 
            type="password"
            placeholder-class="placeholder"
          />
        </view>
      </view>
      
      <button 
        class="login-btn" 
        :loading="loading"
        @click="handleLogin"
      >
        {{ loading ? '登录中...' : '登 录' }}
      </button>
    </view>
    
    <view class="demo-accounts">
      <text class="demo-title">测试账号：</text>
      <view class="account-item">
        <text>管理员：admin / admin123</text>
      </view>
      <view class="account-item">
        <text>学生：zhangsan / 123456</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'
import { useUserStore } from '../../stores/user'

const username = ref('')
const password = ref('')
const loading = ref(false)
const userStore = useUserStore()

const handleLogin = async () => {
  if (!username.value) {
    uni.showToast({ title: '请输入用户名', icon: 'none' })
    return
  }
  if (!password.value) {
    uni.showToast({ title: '请输入密码', icon: 'none' })
    return
  }
  
  loading.value = true
  const result = await userStore.login(username.value, password.value)
  
  if (result.success) {
    uni.showToast({ title: '登录成功', icon: 'success' })
    setTimeout(() => {
      uni.switchTab({ url: '/pages/index/index' })
    }, 1000)
  } else {
    uni.showToast({ title: result.message || '登录失败', icon: 'none' })
  }
  
  loading.value = false
}
</script>

<style lang="scss" scoped>
.login-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 120rpx 60rpx 60rpx;
  box-sizing: border-box;
}

.login-header {
  text-align: center;
  margin-bottom: 100rpx;
  
  .logo {
    font-size: 120rpx;
    display: block;
    margin-bottom: 30rpx;
  }
  
  .title {
    font-size: 40rpx;
    font-weight: 700;
    color: #fff;
    display: block;
    margin-bottom: 16rpx;
  }
  
  .subtitle {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
    display: block;
  }
}

.login-form {
  background-color: #fff;
  border-radius: 32rpx;
  padding: 60rpx 40rpx;
  box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.15);
  
  .form-item {
    margin-bottom: 40rpx;
    
    .input-wrapper {
      display: flex;
      align-items: center;
      background-color: #f5f7fa;
      border-radius: 16rpx;
      padding: 0 30rpx;
      height: 100rpx;
      
      .input-icon {
        font-size: 36rpx;
        margin-right: 20rpx;
      }
      
      input {
        flex: 1;
        height: 100%;
        font-size: 28rpx;
      }
      
      .placeholder {
        color: #909399;
      }
    }
  }
}

.login-btn {
  width: 100%;
  height: 96rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 48rpx;
  font-size: 32rpx;
  font-weight: 600;
  margin-top: 20rpx;
}

.demo-accounts {
  margin-top: 60rpx;
  background-color: rgba(255, 255, 255, 0.15);
  border-radius: 20rpx;
  padding: 30rpx;
  
  .demo-title {
    font-size: 26rpx;
    color: rgba(255, 255, 255, 0.9);
    display: block;
    margin-bottom: 20rpx;
    font-weight: 500;
  }
  
  .account-item {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
    line-height: 2;
  }
}
</style>
