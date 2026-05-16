<template>
    <view class="container">
        <view class="header">
            <view class="user-info">
                <view class="avatar">
                    <text class="avatar-icon">👤</text>
                </view>
                <view class="user-detail">
                    <text class="username">{{ username }}</text>
                    <text class="role">{{ roleText }}</text>
                </view>
            </view>
        </view>
        
        <view class="stats-row">
            <view class="stat-card scholarship" @click="goToPage('/pages/scholarship/list')">
                <view class="stat-icon">🎓</view>
                <text class="stat-value">{{ stats.scholarship }}</text>
                <text class="stat-label">奖学金</text>
            </view>
            <view class="stat-card assistant" @click="goToPage('/pages/assistant/list')">
                <view class="stat-icon">💼</view>
                <text class="stat-value">{{ stats.assistant }}</text>
                <text class="stat-label">助理岗</text>
            </view>
            <view class="stat-card loan" @click="goToPage('/pages/loan/index')">
                <view class="stat-icon">💰</view>
                <text class="stat-value">{{ stats.loan }}</text>
                <text class="stat-label">助学贷款</text>
            </view>
        </view>
        
        <view class="section">
            <view class="section-header">
                <text class="section-title">快捷入口</text>
            </view>
            <view class="quick-grid">
                <view class="quick-item" @click="goToPage('/pages/scholarship/list')">
                    <view class="quick-icon scholarship">🎓</view>
                    <text class="quick-text">奖学金</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/stipend/list')">
                    <view class="quick-icon stipend">💵</view>
                    <text class="quick-text">助学金</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/assistant/list')">
                    <view class="quick-icon assistant">👔</view>
                    <text class="quick-text">助理岗</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/political/index')">
                    <view class="quick-icon political">⭐</view>
                    <text class="quick-text">政治面貌</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/loan/index')">
                    <view class="quick-icon loan">🏦</view>
                    <text class="quick-text">助学贷款</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/leave/list')">
                    <view class="quick-icon leave">📅</view>
                    <text class="quick-text">请假申请</text>
                </view>
            </view>
        </view>
        
        <view class="section" v-if="isAdmin">
            <view class="section-header">
                <text class="section-title">管理审核</text>
            </view>
            <view class="quick-grid">
                <view class="quick-item" @click="goToPage('/pages/admin/scholarship-review')">
                    <view class="quick-icon review">📋</view>
                    <text class="quick-text">奖助审核</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/admin/assistant-review')">
                    <view class="quick-icon review">✅</view>
                    <text class="quick-text">助理审核</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/admin/loan-review')">
                    <view class="quick-icon review">📊</view>
                    <text class="quick-text">贷款审核</text>
                </view>
                <view class="quick-item" @click="goToPage('/pages/admin/leave-review')">
                    <view class="quick-icon review">📝</view>
                    <text class="quick-text">请假审核</text>
                </view>
            </view>
        </view>
        
        <view class="section">
            <view class="section-header">
                <text class="section-title">我的申请</text>
            </view>
            <view class="card" v-for="item in myApplications" :key="item.id">
                <view class="app-header">
                    <text class="app-type">{{ item.type }}</text>
                    <text :class="['tag', getStatusClass(item.status)]">{{ item.status }}</text>
                </view>
                <text class="app-name">{{ item.name }}</text>
                <text class="app-date">{{ item.date }}</text>
            </view>
            <view class="empty" v-if="myApplications.length === 0">
                <text class="empty-icon">📭</text>
                <text class="empty-text">暂无申请记录</text>
            </view>
        </view>
    </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

const username = ref('')
const role = ref('')

const isAdmin = computed(() => role.value === 'admin')

const roleText = computed(() => {
    return role.value === 'admin' ? '管理员' : '学生'
})

const stats = ref({
    scholarship: 3,
    assistant: 6,
    loan: 2
})

const myApplications = ref([
    { id: 1, type: '奖学金', name: '国家奖学金', status: '待审核', date: '2024-11-01' },
    { id: 2, type: '请假', name: '事假', status: '已通过', date: '2024-10-15' }
])

const getStatusClass = (status) => {
    const map = {
        '待审核': 'tag-warning',
        '已通过': 'tag-success',
        '已拒绝': 'tag-danger'
    }
    return map[status] || 'tag-info'
}

const goToPage = (url) => {
    uni.navigateTo({ url })
}

onMounted(() => {
    username.value = uni.getStorageSync('username') || '用户'
    role.value = uni.getStorageSync('role') || 'student'
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 24rpx;
    padding: 40rpx;
    margin-bottom: 30rpx;
}

.user-info {
    display: flex;
    align-items: center;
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

.user-detail {
    flex: 1;
}

.username {
    display: block;
    font-size: 36rpx;
    color: #fff;
    font-weight: bold;
    margin-bottom: 8rpx;
}

.role {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
}

.stats-row {
    display: flex;
    gap: 20rpx;
    margin-bottom: 30rpx;
}

.stat-card {
    flex: 1;
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx 20rpx;
    text-align: center;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.stat-icon {
    font-size: 48rpx;
    margin-bottom: 12rpx;
}

.stat-value {
    display: block;
    font-size: 40rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 8rpx;
}

.stat-label {
    font-size: 24rpx;
    color: #999;
}

.section {
    margin-bottom: 30rpx;
}

.section-header {
    margin-bottom: 20rpx;
}

.section-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.quick-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 20rpx;
}

.quick-item {
    width: calc(33.33% - 14rpx);
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx 20rpx;
    text-align: center;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.quick-icon {
    width: 80rpx;
    height: 80rpx;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 16rpx;
    font-size: 36rpx;
}

.quick-icon.scholarship { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
.quick-icon.stipend { background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%); }
.quick-icon.assistant { background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%); }
.quick-icon.political { background: linear-gradient(135deg, #fa709a 0%, #fee140 100%); }
.quick-icon.loan { background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); }
.quick-icon.leave { background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); }
.quick-icon.review { background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%); }

.quick-text {
    font-size: 24rpx;
    color: #666;
}

.app-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12rpx;
}

.app-type {
    font-size: 24rpx;
    color: #999;
}

.app-name {
    display: block;
    font-size: 30rpx;
    color: #333;
    font-weight: 500;
    margin-bottom: 8rpx;
}

.app-date {
    font-size: 24rpx;
    color: #999;
}

.empty {
    text-align: center;
    padding: 60rpx 0;
}

.empty-icon {
    display: block;
    font-size: 80rpx;
    margin-bottom: 20rpx;
}

.empty-text {
    font-size: 28rpx;
    color: #999;
}
</style>
