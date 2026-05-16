<template>
	<view class="container">
		<view class="search-bar">
			<input v-model="keyword" placeholder="搜索学科..." class="search-input" />
		</view>
		
		<view class="filter-tabs">
			<view 
				class="tab-item" 
				:class="{ active: activeType === '' }"
				@click="activeType = ''"
			>全部</view>
			<view 
				class="tab-item" 
				:class="{ active: activeType === '学术学科' }"
				@click="activeType = '学术学科'"
			>学术学科</view>
			<view 
				class="tab-item" 
				:class="{ active: activeType === '专业学位' }"
				@click="activeType = '专业学位'"
			>专业学位</view>
		</view>

		<view class="discipline-list">
			<view class="discipline-item" v-for="item in filteredList" :key="item.id">
				<view class="item-header">
					<text class="item-code">{{ item.code }}</text>
					<view class="item-tags">
						<text class="tag type-tag" :class="{ 'academic': item.type === '学术学科' }">{{ item.type }}</text>
						<text v-if="item.is_key" class="tag key-tag">重点</text>
					</view>
				</view>
				<text class="item-name">{{ item.name }}</text>
				<view class="item-footer">
					<text class="item-college">{{ item.college }}</text>
					<text class="item-level">{{ item.level }}</text>
				</view>
			</view>
		</view>

		<view v-if="filteredList.length === 0 && !loading" class="empty">
			<text>暂无数据</text>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			keyword: '',
			activeType: '',
			list: [],
			loading: false
		}
	},
	computed: {
		filteredList() {
			let result = this.list
			if (this.activeType) {
				result = result.filter(item => item.type === this.activeType)
			}
			if (this.keyword) {
				result = result.filter(item => 
					item.name.includes(this.keyword) || item.code.includes(this.keyword)
				)
			}
			return result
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
					url: 'http://localhost:8000/api/disciplines',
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
		}
	}
}
</script>

<style scoped>
.container {
	padding: 20rpx;
	min-height: 100vh;
}
.search-bar {
	margin-bottom: 20rpx;
}
.search-input {
	background: #fff;
	border-radius: 50rpx;
	padding: 20rpx 30rpx;
	font-size: 28rpx;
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
.discipline-list {
	display: flex;
	flex-direction: column;
	gap: 20rpx;
}
.discipline-item {
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
	box-shadow: 0 4rpx 20rpx rgba(0,0,0,0.05);
}
.item-header {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 16rpx;
}
.item-code {
	font-size: 28rpx;
	color: #667eea;
	font-weight: bold;
}
.item-tags {
	display: flex;
	gap: 10rpx;
}
.tag {
	font-size: 20rpx;
	padding: 4rpx 12rpx;
	border-radius: 8rpx;
}
.type-tag {
	background: #e8f4fd;
	color: #409eff;
}
.type-tag.academic {
	background: #f0f9eb;
	color: #67c23a;
}
.key-tag {
	background: #fef0f0;
	color: #f56c6c;
}
.item-name {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 16rpx;
}
.item-footer {
	display: flex;
	justify-content: space-between;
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
