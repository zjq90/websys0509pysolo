<template>
    <view class="container">
        <view class="profile-card">
            <view class="avatar-section">
                <view class="avatar">
                    <text class="avatar-icon">👤</text>
                </view>
                <view class="info">
                    <text class="name">{{ studentInfo.name || '未登录' }}</text>
                    <text class="student-id">{{ studentInfo.student_id || '' }}</text>
                </view>
            </view>
            <view class="status-section">
                <text class="status-label">当前政治面貌</text>
                <text class="status-value">{{ studentInfo.political_status || '群众' }}</text>
                <text class="status-date" v-if="studentInfo.political_status_date">
                    认定时间: {{ studentInfo.political_status_date }}
                </text>
            </view>
        </view>
        
        <view class="stats-card">
            <view class="section-header">
                <text class="section-title">政治面貌统计</text>
            </view>
            <view class="stats-grid">
                <view class="stat-item" v-for="item in stats" :key="item.status">
                    <view class="stat-ring">
                    <text class="stat-count">{{ item.count }}</text>
                    </view>
                    <text class="stat-label">{{ item.status }}</text>
                </view>
            </view>
        </view>
        
        <view class="history-card">
            <view class="section-header">
                <text class="section-title">变更记录</text>
            </view>
            <view class="history-item" v-for="item in changeHistory" :key="item.id">
                <view class="history-header">
                    <text class="history-type">{{ item.new_status }}</text>
                    <text class="history-date">{{ item.change_date }}</text>
                </view>
                <text class="history-remark" v-if="item.remark">{{ item.remark }}</text>
            </view>
            <view class="empty" v-if="changeHistory.length === 0">
                <text class="empty-text">暂无变更记录</text>
            </view>
        </view>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const studentInfo = ref({
    name: '张三',
    student_id: '2024001',
    political_status: '共青团员',
    political_status_date: '2020-09-01'
})

const stats = ref([
    { status: '群众', count: 450 },
    { status: '共青团员', count: 820 },
    { status: '中共预备党员', count: 120 },
    { status: '中共党员', count: 310 }
])

const changeHistory = ref([
    {
        id: 1,
        new_status: '共青团员',
        change_date: '2020-09-01',
        remark: '高中时期加入中国共产主义青年团'
    }
])

const loadData = async () => {
    try {
        const statsData = await api.getPoliticalStats()
        if (statsData && statsData.length) {
            stats.value = statsData
        }
    } catch (e) {
        console.error(e)
    }
}

onMounted(() => {
    loadData()
    studentInfo.value.name = uni.getStorageSync('username') || '张三'
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.profile-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20rpx;
    padding: 40rpx 30rpx;
    margin-bottom: 20rpx;
}

.avatar-section {
    display: flex;
    align-items: center;
    margin-bottom: 30rpx;
}

.avatar {
    width: 100rpx;
    height: 100rpx;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 24rpx;
}

.avatar-icon {
    font-size: 50rpx;
}

.info {
    flex: 1;
}

.name {
    display: block;
    font-size: 32rpx;
    color: #fff;
    font-weight: bold;
    margin-bottom: 8rpx;
}

.student-id {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
}

.status-section {
    background: rgba(255, 255, 255, 0.15);
    border-radius: 16rpx;
    padding: 24rpx;
}

.status-label {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
    margin-bottom: 12rpx;
}

.status-value {
    display: block;
    font-size: 36rpx;
    color: #fff;
    font-weight: bold;
    margin-bottom: 8rpx;
}

.status-date {
    font-size: 22rpx;
    color: rgba(255, 255, 255, 0.7);
}

.stats-card {
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.section-header {
    margin-bottom: 24rpx;
}

.section-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.stats-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 20rpx;
}

.stat-item {
    width: calc(50% - 10rpx);
    text-align: center;
    padding: 20rpx;
    background: #f5f7fa;
    border-radius: 16rpx;
}

.stat-ring {
    width: 80rpx;
    height: 80rpx;
    border-radius: 50%;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 12rpx;
}

.stat-count {
    font-size: 28rpx;
    font-weight: bold;
    color: #fff;
}

.stat-label {
    font-size: 24rpx;
    color: #666;
}

.history-card {
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.history-item {
    padding: 20rpx 0;
    border-bottom: 1rpx solid #f5f7fa;
}

.history-item:last-child {
    border-bottom: none;
}

.history-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 8rpx;
}

.history-type {
    font-size: 28rpx;
    font-weight: bold;
    color: #333;
}

.history-date {
    font-size: 24rpx;
    color: #999;
}

.history-remark {
    font-size: 24rpx;
    color: #666;
}

.empty {
    text-align: center;
    padding: 40rpx 0;
}

.empty-text {
    font-size: 26rpx;
    color: #999;
}
</style>
