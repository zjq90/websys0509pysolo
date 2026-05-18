<template>
  <view class="login-container">
    <view class="login-header">
      <view class="logo">
        <text class="logo-icon">📚</text>
      </view>
      <text class="title">研究生考勤管理系统</text>
      <text class="subtitle">Attendance Management System</text>
    </view>
    
    <view class="login-form">
      <view class="form-item">
        <text class="label">用户名</text>
        <input 
          v-model="form.username" 
          class="input" 
          placeholder="请输入用户名"
          placeholder-class="placeholder"
        />
      </view>
      
      <view class="form-item">
        <text class="label">密码</text>
        <input 
          v-model="form.password" 
          class="input" 
          type="password"
          placeholder="请输入密码"
          placeholder-class="placeholder"
        />
      </view>
      
      <button class="login-btn" @click="handleLogin" :disabled="loading">
        {{ loading ? '登录中...' : '登 录' }}
      </button>
    </view>
    
    <view class="tips">
      <text class="tip-item">管理员账号：admin / admin123</text>
      <text class="tip-item">学生账号：student001 / 123456</text>
    </view>
  </view>
</template>

<script>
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
          title: '请输入用户名和密码',
          icon: 'none'
        })
        return
      }
      
      this.loading = true
      
      try {
        const res = await uni.request({
          url: '/api/auth/login/json',
          method: 'POST',
          header: {
            'Content-Type': 'application/json'
          },
          data: {
            username: this.form.username,
            password: this.form.password
          }
        })
        
        if (res.data.access_token) {
          uni.setStorageSync('token', res.data.access_token)
          uni.setStorageSync('user', JSON.stringify(res.data.user))
          
          uni.showToast({
            title: '登录成功',
            icon: 'success'
          })
          
          setTimeout(() => {
            uni.switchTab({
              url: '/pages/tabbar/home'
            })
          }, 1000)
        } else {
          uni.showToast({
            title: res.data.detail || '登录失败',
            icon: 'none'
          })
        }
      } catch (error) {
        console.error('登录错误:', error)
        uni.showToast({
          title: '登录失败，请检查网络',
          icon: 'none'
        })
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
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 100rpx 60rpx;
}

.login-header {
  text-align: center;
  margin-bottom: 100rpx;
}

.logo {
  width: 160rpx;
  height: 160rpx;
  background: rgba(255, 255, 255, 0.2);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto 40rpx;
}

.logo-icon {
  font-size: 80rpx;
}

.title {
  display: block;
  font-size: 44rpx;
  font-weight: bold;
  color: #fff;
  margin-bottom: 16rpx;
}

.subtitle {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.8);
}

.login-form {
  background: #fff;
  border-radius: 24rpx;
  padding: 60rpx 40rpx;
  box-shadow: 0 10rpx 40rpx rgba(0, 0, 0, 0.1);
}

.form-item {
  margin-bottom: 40rpx;
}

.label {
  display: block;
  font-size: 28rpx;
  color: #606266;
  margin-bottom: 16rpx;
}

.input {
  height: 88rpx;
  line-height: 88rpx;
  border: 2rpx solid #e4e7ed;
  border-radius: 12rpx;
  padding: 0 24rpx;
  font-size: 30rpx;
  color: #303133;
  background-color: #fff;
}

.placeholder {
  color: #c0c4cc;
}

.login-btn {
  width: 100%;
  height: 88rpx;
  line-height: 88rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 44rpx;
  font-size: 32rpx;
  font-weight: 500;
}

.login-btn[disabled] {
  opacity: 0.6;
}

.tips {
  margin-top: 60rpx;
  text-align: center;
}

.tip-item {
  display: block;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 12rpx;
}
</style>
