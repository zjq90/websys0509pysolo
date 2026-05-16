<template>
	<view class="container">
		<view class="stats-grid">
			<view class="stat-card">
				<text class="stat-number">{{ stats.totalStudents || 0 }}</text>
				<text class="stat-label">学生总数</text>
			</view>
			<view class="stat-card">
				<text class="stat-number">{{ stats.totalDisciplines || 0 }}</text>
				<text class="stat-label">学科数量</text>
			</view>
			<view class="stat-card">
				<text class="stat-number">{{ stats.totalTheses || 0 }}</text>
				<text class="stat-label">论文总数</text>
			</view>
			<view class="stat-card">
				<text class="stat-number">{{ stats.pendingReviews || 0 }}</text>
				<text class="stat-label">待评审</text>
			</view>
		</view>

		<view class="section">
			<view class="section-title">招生趋势</view>
			<view class="chart-placeholder">
				<view class="chart-bars">
					<view class="chart-bar" v-for="(item, index) in enrollmentTrend" :key="index">
						<view class="bar" :style="{ height: (item.plan_count / 40 * 100) + 'rpx' }"></view>
						<text class="bar-label">{{ item.year }}</text>
					</view>
				</view>
			</view>
		</view>

		<view class="section">
			<view class="section-title">学科分布</view>
			<view class="discipline-dist">
				<view class="dist-item" v-for="(item, index) in disciplineDist" :key="index">
					<view class="dist-bar">
						<view class="dist-fill" :style="{ width: (item.student_count / 3 * 100) + '%', background: colors[index % colors.length] }"></view>
					</view>
					<text class="dist-label">{{ item.name }}: {{ item.student_count }}人</text>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			stats: {
				totalStudents: 0,
				totalDisciplines: 0,
				totalTheses: 0,
				pendingReviews: 0
			},
			enrollmentTrend: [],
			disciplineDist: [],
			colors: ['#667eea', '#764ba2', '#11998e', '#38ef7d', '#f093fb']
		}
	},
	onLoad() {
		this.loadData()
	},
	methods: {
		async loadData() {
			const token = uni.getStorageSync('token')
			try {
				const res = await uni.request({
					url: 'http://localhost:8000/api/statistics',
					header: { 'Authorization': `Bearer ${token}` }
				})
				if (!res[0]) {
					const data = res[1].data
					this.stats = {
						totalStudents: data.total_students || 0,
						totalDisciplines: data.total_disciplines || 0,
						totalTheses: data.total_theses || 0,
						pendingReviews: data.review_statistics?.find?.(r => r.status === '待评审')?.count || 0
					}
					this.enrollmentTrend = data.enrollment_trend || []
					this.disciplineDist = data.discipline_distribution || []
				}
			} catch (e) {
				console.log(e)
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
.stats-grid {
	display: flex;
	flex-wrap: wrap;
	gap: 20rpx;
	margin-bottom: 30rpx;
}
.stat-card {
	width: calc(50% - 10rpx);
	background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
	border-radius: 16rpx;
	padding: 30rpx;
	text-align: center;
	color: #fff;
}
.stat-card:nth-child(2) {
	background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
}
.stat-card:nth-child(3) {
	background: linear-gradient(135deg, #eb3349 0%, #f45c43 100%);
}
.stat-card:nth-child(4) {
	background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}
.stat-number {
	font-size: 48rpx;
	font-weight: bold;
	display: block;
	margin-bottom: 8rpx;
}
.stat-label {
	font-size: 24rpx;
	opacity: 0.9;
}
.section {
	background: #fff;
	border-radius: 16rpx;
	padding: 30rpx;
	margin-bottom: 20rpx;
}
.section-title {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
	margin-bottom: 30rpx;
}
.chart-placeholder {
	height: 300rpx;
	display: flex;
	align-items: flex-end;
	justify-content: center;
}
.chart-bars {
	display: flex;
	align-items: flex-end;
	gap: 40rpx;
}
.chart-bar {
	display: flex;
	flex-direction: column;
	align-items: center;
}
.bar {
	width: 40rpx;
	background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
	border-radius: 8rpx 8rpx 0 0;
	margin-bottom: 10rpx;
}
.bar-label {
	font-size: 22rpx;
	color: #999;
}
.discipline-dist {
	display: flex;
	flex-direction: column;
	gap: 20rpx;
}
.dist-item {
	display: flex;
	flex-direction: column;
	gap: 10rpx;
}
.dist-bar {
	height: 20rpx;
	background: #f0f0f0;
	border-radius: 10rpx;
	overflow: hidden;
}
.dist-fill {
	height: 100%;
	border-radius: 10rpx;
	transition: width 0.3s;
}
.dist-label {
	font-size: 24rpx;
	color: #666;
}
</style>
