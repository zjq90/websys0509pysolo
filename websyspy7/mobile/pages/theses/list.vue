<template>
	<view class="container">
		<view class="filter-tabs">
			<view 
				class="tab-item" 
				:class="{ active: activeStatus === '' }"
				@click="activeStatus = ''"
			>全部</view>
			<view 
				class="tab-item" 
				:class="{ active: activeStatus === '待评审' }"
				@click="activeStatus = '待评审'"
			>待评审</view>
			<view 
				class="tab-item" 
				:class="{ active: activeStatus === '已评审' }"
				@click="activeStatus = '已评审'"
			>已评审</view>
		</view>

		<view class="thesis-list">
			<view class="thesis-item" v-for="item in filteredList" :key="item.id">
				<view class="item-header">
					<text class="item-title">{{ item.title }}</text>
					<text class="item-status" :class="getStatusClass(item.status)">{{ item.status }}</text>
				</view>
				<view class="item-meta">
					<text class="meta-item">关键词: {{ item.keywords || '-' }}</text>
				</view>
				<view class="item-footer">
					<text class="meta-date">{{ item.submission_date || '-' }}</text>
				</view>
			</view>
		</view>

		<view v-if="filteredList.length === 0 && !loading" class="empty">
			<text>暂无论文</text>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			activeStatus: '',
			list: [],
			loading: false
		}
	},
	computed: {
		filteredList() {
			if (!this.activeStatus) return this.list
			return this.list.filter(item => item.status === this.activeStatus)
		}
	},
	onLoad() {
		this.loadData()
	},
	methods: {
		async loadData() {
			this.loading = true
			const token = uni.getStorageSync('token')
			try {
				const res = await uni.request({
					url: 'http://localhost:8000/api/theses',
					header: { 'Authorization': `Bearer ${token}` }
				})
				if (!res[0]) {
					this.list = res[1].data
				}
			} catch (e) {
				console.log(e)
			} finally {
				this.loading = false
			}
		},
		getStatusClass(status) {
			const classes = {
				'待评审': 'status-warning',
				'已评审': 'status-success',
				'评审中': 'status-primary'
			}
			return classes[status] || ''
		}
	}
}
</script>

<style scoped>
.container {
	padding: 20rpx;
	min-height: 100vh;
}
.filter-tabs {
	display: flex;
	background: #fff;
	border-radius: 12rpx;
	padding: 10rpx;
	margin-bottom: 20rpx;
}
.tab-item {
	flex: 1;
	text-align: center;
	padding: 16rpx 0;
	font-size: 26rpx;
	color: #666;
	border-radius: 8rpx;
}
.tab-item.active {
	background: #667eea;
	color: #fff;
}
.thesis-list {
	display: flex;
	flex-direction: column;
	gap: 20rpx;
}
.thesis-item {
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
	box-shadow: 0 4rpx 20rpx rgba(0,0,0,0.05);
}
.item-header {
	display: flex;
	justify-content: space-between;
	align-items: flex-start;
	margin-bottom: 20rpx;
}
.item-title {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
	flex: 1;
	margin-right: 20rpx;
	display: -webkit-box;
	-webkit-box-orient: vertical;
	-webkit-line-clamp: 2;
	overflow: hidden;
}
.item-status {
	font-size: 22rpx;
	padding: 6rpx 16rpx;
	border-radius: 20rpx;
	white-space: nowrap;
}
.status-warning {
	background: #fdf6ec;
	color: #e6a23c;
}
.status-success {
	background: #f0f9eb;
	color: #67c23a;
}
.status-primary {
	background: #ecf5ff;
	color: #409eff;
}
.item-meta {
	margin-bottom: 16rpx;
}
.meta-item {
	font-size: 24rpx;
	color: #666;
	display: -webkit-box;
	-webkit-box-orient: vertical;
	-webkit-line-clamp: 1;
	overflow: hidden;
}
.item-footer {
	display: flex;
	justify-content: space-between;
}
.meta-date {
	font-size: 24rpx;
	color: #999;
}
.empty {
	text-align: center;
	padding: 100rpx 0;
	color: #999;
	font-size: 28rpx;
}
</style>
