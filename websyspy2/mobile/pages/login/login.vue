<template>
    <view class="login-container">
        <view class="login-header">
            <text class="title">研究生学籍管理系统</text>
            <text class="subtitle">欢迎使用，请先登录</text>
        </view>
        
        <view class="login-form">
            <view class="form-item">
                <text class="label">账号</text>
                <input 
                    class="input" 
                    v-model="form.username" 
                    placeholder="请输入学号/管理员账号"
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
        
        <view class="tips">
            <text class="tip-text">测试账号：</text>
            <text class="tip-text">学生：2024001 / 123456</text>
            <text class="tip-text">管理员：admin / admin123</text>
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
                    title: '请输入账号和密码',
                    icon: 'none'
                })
                return
            }
            
            this.loading = true
            try {
                uni.setStorageSync('token', 'mock_token_' + Date.now())
                uni.setStorageSync('user', {
                    username: this.form.username,
                    name: this.form.username === 'admin' ? '管理员' : '学生用户',
                    role: this.form.username === 'admin' ? 'admin' : 'student'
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
                uni.showToast({
                    title: '登录失败',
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
    padding: 100rpx 40rpx;
}

.login-header {
    text-align: center;
    margin-bottom: 80rpx;
}

.title {
    display: block;
    font-size: 48rpx;
    font-weight: bold;
    color: #fff;
    margin-bottom: 20rpx;
}

.subtitle {
    display: block;
    font-size: 28rpx;
    color: rgba(255, 255, 255, 0.8);
}

.login-form {
    background: #fff;
    border-radius: 20rpx;
    padding: 60rpx 40rpx;
    box-shadow: 0 10rpx 40rpx rgba(0, 0, 0, 0.15);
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
    width: 100%;
    height: 88rpx;
    line-height: 88rpx;
    padding: 0 20rpx;
    border: 2rpx solid #dcdfe6;
    border-radius: 12rpx;
    font-size: 30rpx;
    box-sizing: border-box;
}

.input:focus {
    border-color: #409eff;
}

.login-btn {
    width: 100%;
    height: 88rpx;
    line-height: 88rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 12rpx;
    font-size: 32rpx;
    font-weight: 500;
    margin-top: 20rpx;
}

.tips {
    margin-top: 60rpx;
    text-align: center;
}

.tip-text {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.7);
    line-height: 1.8;
}
</style>
