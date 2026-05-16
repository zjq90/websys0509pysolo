<template>
    <view class="login-container">
        <view class="login-header">
            <view class="logo">
                <text class="logo-icon">🎓</text>
            </view>
            <text class="title">研究生管理系统</text>
            <text class="subtitle">Graduate Management System</text>
        </view>
        
        <view class="login-form">
            <view class="form-item">
                <text class="label">用户名</text>
                <input 
                    class="input" 
                    v-model="username" 
                    placeholder="请输入用户名"
                    placeholder-class="placeholder"
                />
            </view>
            <view class="form-item">
                <text class="label">密码</text>
                <input 
                    class="input" 
                    v-model="password" 
                    type="password"
                    placeholder="请输入密码"
                    placeholder-class="placeholder"
                />
            </view>
            
            <button class="login-btn" @click="handleLogin" :loading="loading">
                登录
            </button>
        </view>
        
        <view class="tips">
            <text class="tip-item">👤 学生账号: student1 / student123</text>
            <text class="tip-item">🔑 管理员账号: admin / admin123</text>
        </view>
    </view>
</template>

<script setup>
import { ref } from 'vue'
import { api } from '@/utils/request.js'

const username = ref('')
const password = ref('')
const loading = ref(false)

const handleLogin = async () => {
    if (!username.value || !password.value) {
        uni.showToast({
            title: '请输入用户名和密码',
            icon: 'none'
        })
        return
    }
    
    loading.value = true
    try {
        const formData = new URLSearchParams()
        formData.append('username', username.value)
        formData.append('password', password.value)
        
        const res = await uni.request({
            url: 'http://localhost:8000/api/auth/login',
            method: 'POST',
            header: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            data: formData.toString()
        })
        
        if (res[1].statusCode === 200) {
            const data = res[1].data
            uni.setStorageSync('token', data.access_token)
            uni.setStorageSync('role', data.role)
            uni.setStorageSync('username', username.value)
            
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
    } catch (error) {
        console.error('登录失败:', error)
        uni.showToast({
            title: '登录失败，请检查账号密码',
            icon: 'none'
        })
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

.login-header {
    text-align: center;
    margin-bottom: 80rpx;
}

.logo {
    width: 160rpx;
    height: 160rpx;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 30rpx;
}

.logo-icon {
    font-size: 80rpx;
}

.title {
    display: block;
    font-size: 44rpx;
    color: #fff;
    font-weight: bold;
    margin-bottom: 10rpx;
}

.subtitle {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.7);
}

.login-form {
    background: #fff;
    border-radius: 32rpx;
    padding: 60rpx 40rpx;
    box-shadow: 0 20rpx 60rpx rgba(0, 0, 0, 0.15);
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
    background: #f5f7fa;
    border-radius: 16rpx;
    padding: 0 30rpx;
    font-size: 28rpx;
    color: #333;
}

.placeholder {
    color: #999;
}

.login-btn {
    width: 100%;
    height: 88rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 50rpx;
    font-size: 32rpx;
    font-weight: bold;
    margin-top: 20rpx;
}

.tips {
    margin-top: 60rpx;
    padding: 0 20rpx;
}

.tip-item {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
    line-height: 1.8;
}
</style>
