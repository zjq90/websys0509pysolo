<template>
  <view class="login-container">
    <view class="logo-section">
      <view class="logo">
        <text class="logo-text">研</text>
      </view>
      <view class="app-title">研究生管理系统</view>
      <view class="app-subtitle">Graduate Management System</view>
    </view>
    
    <view class="form-section">
      <view class="form-item">
        <input 
          v-model="form.username" 
          class="input" 
          placeholder="请输入用户名"
        />
      </view>
      <view class="form-item">
        <input 
          v-model="form.password" 
          type="password" 
          class="input" 
          placeholder="请输入密码"
        />
      </view>
      
      <button class="login-btn" @click="handleLogin" :loading="loading">
        登录
      </button>
    </view>
    
    <view class="tips-section">
      <view class="tips-title">测试账号：</view>
      <view class="tips-item">管理员：admin / 123456</view>
      <view class="tips-item">导师：supervisor1 / 123456</view>
      <view class="tips-item">学生：student1 / 123456</view>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      form: {
        username: '',
        password: ''
      },
      loading: false
    }
  },
  methods: {
    async handleLogin() {
      if (!this.form.username || !this.form.password) {
        uni.showToast({
          title: '请填写完整信息',
          icon: 'none'
        })
        return
      }
      
      this.loading = true
      try {
        const res = await request({
          url: '/auth/login',
          method: 'POST',
          data: {
            username: this.form.username,
            password: this.form.password
          }
        })
        
        uni.setStorageSync('token', res.access_token)
        uni.setStorageSync('user', res.user)
        
        uni.showToast({
          title: '登录成功',
          icon: 'success'
        })
        
        setTimeout(() => {
          uni.switchTab({
            url: '/pages/index/index'
          })
        }, 1000)
      } catch (err) {
        console.error(err)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.login-container {
  min-height: 100vh;
  padding: 100rpx 60rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.logo-section {
  text-align: center;
  margin-bottom: 100rpx;
}

.logo {
  width: 160rpx;
  height: 160rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  margin: 0 auto 30rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.logo-text {
  font-size: 80rpx;
  color: #fff;
  font-weight: bold;
}

.app-title {
  font-size: 44rpx;
  color: #fff;
  font-weight: 600;
  margin-bottom: 10rpx;
}

.app-subtitle {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.8);
}

.form-section {
  background: #fff;
  border-radius: 20rpx;
  padding: 60rpx 40rpx;
  margin-bottom: 40rpx;
}

.form-item {
  margin-bottom: 30rpx;
}

.input {
  width: 100%;
  height: 88rpx;
  border: 1px solid #e5e5e5;
  border-radius: 12rpx;
  padding: 0 30rpx;
  font-size: 30rpx;
  box-sizing: border-box;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 12rpx;
  font-size: 32rpx;
  font-weight: 600;
}

.tips-section {
  background: rgba(255, 255, 255, 0.15);
  border-radius: 16rpx;
  padding: 30rpx;
}

.tips-title {
  font-size: 28rpx;
  color: #fff;
  font-weight: 600;
  margin-bottom: 15rpx;
}

.tips-item {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.9);
  line-height: 1.8;
}
</style>
