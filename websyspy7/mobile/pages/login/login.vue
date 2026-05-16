<template>
	<view class="container">
		<view class="header">
			<text class="title">研究生管理系统</text>
			<text class="subtitle">Graduate Management System</text>
		</view>
		<view class="form">
			<view class="form-item">
				<input v-model="username" placeholder="请输入用户名" class="input" />
			</view>
			<view class="form-item">
				<input v-model="password" type="password" placeholder="请输入密码" class="input" />
			</view>
			<button class="login-btn" @click="handleLogin">登 录</button>
		</view>
		<view class="tips">
			<text>管理员: admin / admin123</text>
			<text>学生: student1 / student123</text>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			username: '',
			password: ''
		}
	},
	methods: {
		handleLogin() {
			if (!this.username || !this.password) {
				uni.showToast({ title: '请输入用户名和密码', icon: 'none' })
				return
			}
			uni.request({
				url: 'http://localhost:8000/api/login',
				method: 'POST',
				data: {
					username: this.username,
					password: this.password
				},
				success: (res) => {
					uni.setStorageSync('token', res.data.access_token)
					uni.setStorageSync('user', JSON.stringify(res.data.user))
					uni.showToast({ title: '登录成功' })
					setTimeout(() => {
						uni.switchTab({ url: '/pages/index/index' })
					}, 1000)
				},
				fail: () => {
					uni.showToast({ title: '登录失败', icon: 'none' })
				}
			})
		}
	}
}
</script>

<style scoped>
.container {
	padding: 60rpx 40rpx;
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	min-height: 100vh;
}
.header {
	text-align: center;
	margin-bottom: 80rpx;
}
.title {
	font-size: 48rpx;
	font-weight: bold;
	color: #fff;
	display: block;
	margin-bottom: 20rpx;
}
.subtitle {
	font-size: 28rpx;
	color: rgba(255,255,255,0.8);
}
.form {
	background: #fff;
	border-radius: 16rpx;
	padding: 60rpx 40rpx;
	box-shadow: 0 10rpx 40rpx rgba(0,0,0,0.2);
}
.form-item {
	margin-bottom: 40rpx;
}
.input {
	height: 88rpx;
	line-height: 88rpx;
	border: 2rpx solid #e5e5e5;
	border-radius: 12rpx;
	padding: 0 20rpx;
	font-size: 28rpx;
}
.login-btn {
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	color: #fff;
	height: 88rpx;
	line-height: 88rpx;
	border-radius: 12rpx;
	font-size: 32rpx;
	font-weight: bold;
	border: none;
}
.tips {
	margin-top: 60rpx;
	text-align: center;
	color: rgba(255,255,255,0.8);
	font-size: 24rpx;
	line-height: 1.8;
}
.tips text {
	display: block;
}
</style>
