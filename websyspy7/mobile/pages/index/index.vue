<template>
	<view class="container">
		<view class="header">
			<text class="greeting">欢迎回来</text>
			<text class="username">{{ user.real_name || '-' }}</text>
		</view>

		<view class="stats-grid">
			<view class="stat-item" v-for="(item, index) in stats" :key="index">
				<text class="stat-number">{{ item.value }}</text>
				<text class="stat-label">{{ item.label }}</text>
			</view>
		</view>

		<view class="section">
			<view class="section-header">
				<text class="section-title">快捷功能</text>
			</view>
			<view class="quick-actions">
				<view class="action-item" @click="goTo('/pages/disciplines/list')">
					<view class="action-icon" style="background: #667eea;">
						<text>📚</text>
					</view>
					<text class="action-label">学科列表</text>
				</view>
				<view class="action-item" @click="goTo('/pages/theses/list')">
					<view class="action-icon" style="background: #11998e;">
						<text>📄</text>
					</view>
					<text class="action-label">论文管理</text>
				</view>
				<view class="action-item" @click="goTo('/pages/statistics/index')">
					<view class="action-icon" style="background: #eb3349;">
						<text>📊</text>
					</view>
					<text class="action-label">数据统计</text>
				</view>
				<view class="action-item" @click="goTo('/pages/profile/index')">
					<view class="action-icon" style="background: #f093fb;">
						<text>👤</text>
					</view>
					<text class="action-label">个人中心</text>
				</view>
			</view>
		</view>

		<view class="section" v-if="recentTheses.length > 0">
			<view class="section-header">
				<text class="section-title">最近论文</text>
			</view>
			<view class="thesis-list">
				<view class="thesis-item" v-for="(item, index) in recentTheses" :key="index">
					<text class="thesis-title">{{ item.title }}</text>
					<view class="thesis-meta">
						<text class="thesis-status" :style="{ background: getStatusColor(item.status) }">
							{{ item.status }}
						</text>
					</view>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			user: {},
			stats: [
				{ label: '学生总数', value: 0 },
				{ label: '学科数量', value: 0 },
				{ label: '论文总数', value: 0 },
				{ label: '待评审', value: 0 }
			],
			recentTheses: []
		}
	},
	onShow() {
		const userStr = uni.getStorageSync('user')
		if (userStr) {
			this.user = JSON.parse(userStr)
		} else {
			uni.redirectTo({ url: '/pages/login/login' })
		}
		this.loadData()
	},
	methods: {
		goTo(url) {
			uni.navigateTo({ url })
		},
		getStatusColor(status) {
			const colors = {
				'待评审': '#f5a623',
				'已评审': '#4cd964',
				'评审中': '#007aff'
			}
			return colors[status] || '#999'
		},
		async loadData() {
			const token = uni.getStorageSync('token')
			try {
				const res = await uni.request({
					url: 'http://localhost:8000/api/statistics',
					header: { 'Authorization': `Bearer ${token}` }
				})
				if (res[0]) return
				const data = res[1].data
				this.stats[0].value = data.total_students || 0
				this.stats[1].value = data.total_disciplines || 0
				this.stats[2].value = data.total_theses || 0
				this.stats[3].value = data.review_statistics?.find?.(r => r.status === '待评审')?.count || 0
			} catch (e) {
				console.log(e)
			}
		}
	}
}
</script>

<style scoped>
.container {
	min-height: 100vh;
	background: #f5f7fa;
	padding-bottom: 120rpx;
}
.header {
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	padding: 60rpx 40rpx;
	color: #fff;
}
.greeting {
	font-size: 28rpx;
	opacity: 0.8;
	display: block;
	margin-bottom: 10rpx;
}
.username {
	font-size: 40rpx;
	font-weight: bold;
}
.stats-grid {
	display: flex;
	padding: 0 20rpx;
	margin-top: -40rpx;
}
.stat-item {
	flex: 1;
	background: #fff;
	margin: 0 10rpx;
	padding: 30rpx 0;
	border-radius: 16rpx;
	text-align: center;
	box-shadow: 0 4rpx 20rpx rgba(0,0,0,0.08);
}
.stat-number {
	font-size: 36rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 8rpx;
}
.stat-label {
	font-size: 22rpx;
	color: #999;
}
.section {
	margin: 30rpx;
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
}
.section-header {
	margin-bottom: 20rpx;
}
.section-title {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
}
.quick-actions {
	display: flex;
	flex-wrap: wrap;
}
.action-item {
	width: 25%;
	text-align: center;
	margin-bottom: 20rpx;
}
.action-icon {
	width: 80rpx;
	height: 80rpx;
	border-radius: 50%;
	display: flex;
	align-items: center;
	justify-content: center;
	margin: 0 auto 10rpx;
	font-size: 36rpx;
}
.action-label {
	font-size: 24rpx;
	color: #666;
}
.thesis-item {
	padding: 20rpx 0;
	border-bottom: 1rpx solid #f0f0f0;
	display: flex;
	justify-content: space-between;
	align-items: center;
}
.thesis-item:last-child {
	border-bottom: none;
}
.thesis-title {
	font-size: 28rpx;
	color: #333;
	flex: 1;
	overflow: hidden;
	text-overflow: ellipsis;
	white-space: nowrap;
}
.thesis-status {
	font-size: 22rpx;
	color: #fff;
	padding: 6rpx 16rpx;
	border-radius: 20rpx;
}
</style>
