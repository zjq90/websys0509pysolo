<template>
	<view class="container">
		<view class="profile-header">
			<view class="avatar">
				<text class="avatar-text">{{ avatarText }}</text>
			</view>
			<view class="user-info">
				<text class="username">{{ user.real_name }}</text>
				<text class="role-tag">{{ user.role === 'admin' ? '管理员' : '学生' }}</text>
			</view>
		</view>

		<view class="info-card">
			<view class="info-title">基本信息</view>
			<view class="info-item">
				<text class="info-label">用户名</text>
				<text class="info-value">{{ user.username }}</text>
			</view>
			<view class="info-item">
				<text class="info-label">邮箱</text>
				<text class="info-value">{{ user.email || '-' }}</text>
			</view>
			<view class="info-item">
				<text class="info-label">电话</text>
				<text class="info-value">{{ user.phone || '-' }}</text>
			</view>
		</view>

		<view class="menu-list">
			<view class="menu-item" @click="goTo('/pages/statistics/index')">
				<text class="menu-icon">📊</text>
				<text class="menu-text">数据统计</text>
				<text class="menu-arrow">›</text>
			</view>
			<view class="menu-item" @click="goTo('/pages/theses/list')">
				<text class="menu-icon">📄</text>
				<text class="menu-text">我的论文</text>
				<text class="menu-arrow">›</text>
			</view>
		</view>

		<view class="logout-btn" @click="handleLogout">
			<text>退出登录</text>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			user: {}
		}
	},
	computed: {
		avatarText() {
			return this.user.real_name ? this.user.real_name.charAt(0) : 'U'
		}
	},
	onShow() {
		const userStr = uni.getStorageSync('user')
		if (userStr) {
			this.user = JSON.parse(userStr)
		}
	},
	methods: {
		goTo(url) {
			uni.navigateTo({ url })
		},
		handleLogout() {
			uni.showModal({
				title: '提示',
				content: '确定要退出登录吗？',
				success: (res) => {
					if (res.confirm) {
						uni.removeStorageSync('token')
						uni.removeStorageSync('user')
						uni.reLaunch({ url: '/pages/login/login' })
					}
				}
			})
		}
	}
}
</script>

<style scoped>
.container {
	min-height: 100vh;
	padding: 20rpx;
}
.profile-header {
	display: flex;
	align-items: center;
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	border-radius: 16rpx;
	padding: 40rpx 30rpx;
	margin-bottom: 30rpx;
}
.avatar {
	width: 120rpx;
	height: 120rpx;
	border-radius: 50%;
	background: rgba(255,255,255,0.3);
	display: flex;
	align-items: center;
	justify-content: center;
	margin-right: 30rpx;
}
.avatar-text {
	font-size: 48rpx;
	font-weight: bold;
	color: #fff;
}
.user-info {
	flex: 1;
}
.username {
	font-size: 36rpx;
	font-weight: bold;
	color: #fff;
	display: block;
	margin-bottom: 10rpx;
}
.role-tag {
	font-size: 24rpx;
	color: rgba(255,255,255,0.9);
	background: rgba(255,255,255,0.2);
	padding: 6rpx 20rpx;
	border-radius: 20rpx;
}
.info-card {
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
	margin-bottom: 20rpx;
}
.info-title {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
	margin-bottom: 20rpx;
}
.info-item {
	display: flex;
	justify-content: space-between;
	padding: 20rpx 0;
	border-bottom: 1rpx solid #f5f5f5;
}
.info-item:last-child {
	border-bottom: none;
}
.info-label {
	font-size: 28rpx;
	color: #999;
}
.info-value {
	font-size: 28rpx;
	color: #333;
}
.menu-list {
	background: #fff;
	border-radius: 16rpx;
	overflow: hidden;
	margin-bottom: 40rpx;
}
.menu-item {
	display: flex;
	align-items: center;
	padding: 30rpx;
	border-bottom: 1rpx solid #f5f5f5;
}
.menu-item:last-child {
	border-bottom: none;
}
.menu-icon {
	font-size: 36rpx;
	margin-right: 20rpx;
}
.menu-text {
	flex: 1;
	font-size: 28rpx;
	color: #333;
}
.menu-arrow {
	font-size: 32rpx;
	color: #ccc;
}
.logout-btn {
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
	text-align: center;
	font-size: 30rpx;
	color: #f56c6c;
	font-weight: bold;
}
</style>
