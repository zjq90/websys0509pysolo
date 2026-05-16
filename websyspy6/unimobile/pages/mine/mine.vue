<template>
    <view class="container">
        <view class="header">
            <view class="avatar">
                <text class="avatar-icon">👤</text>
            </view>
            <view class="user-info">
                <text class="username">{{ username }}</text>
                <text class="role">{{ isAdmin ? '管理员' : '学生用户' }}</text>
            </view>
        </view>
        
        <view class="stats-card">
            <view class="stat-item">
                <text class="stat-value">{{ stats.scholarship }}</text>
                <text class="stat-label">奖学金申请</text>
            </view>
            <view class="stat-item">
                <text class="stat-value">{{ stats.leave }}</text>
                <text class="stat-label">请假申请</text>
            </view>
            <view class="stat-item">
                <text class="stat-value">{{ stats.loan }}</text>
                <text class="stat-label">助学贷款</text>
            </view>
        </view>
        
        <view class="menu-list">
            <view class="menu-item" @click="goTo('/pages/assistant/list')">
                <text class="menu-icon">💼</text>
                <text class="menu-text">助理岗位</text>
                <text class="menu-arrow">›</text>
            </view>
            
            <view class="menu-item" @click="goTo('/pages/political/index')">
                <text class="menu-icon">⭐</text>
                <text class="menu-text">政治面貌</text>
                <text class="menu-arrow">›</text>
            </view>
            
            <view class="menu-item" @click="goTo('/pages/loan/index')">
                <text class="menu-icon">💰</text>
                <text class="menu-text">助学贷款</text>
                <text class="menu-arrow">›</text>
            </view>
        </view>
        
        <view class="menu-list" v-if="isAdmin">
            <view class="menu-header">
                <text class="menu-title">管理功能</text>
            </view>
            <view class="menu-item" @click="goTo('/pages/admin/scholarship-review')">
                <text class="menu-icon">📋</text>
                <text class="menu-text">奖助审核</text>
                <view class="badge" v-if="pendingCount.scholarship > 0">
                    <text class="badge-text">{{ pendingCount.scholarship }}</text>
                </view>
                <text class="menu-arrow">›</text>
            </view>
            <view class="menu-item" @click="goTo('/pages/admin/leave-review')">
                <text class="menu-icon">📝</text>
                <text class="menu-text">请假审核</text>
                <view class="badge" v-if="pendingCount.leave > 0">
                    <text class="badge-text">{{ pendingCount.leave }}</text>
                </view>
                <text class="menu-arrow">›</text>
            </view>
            <view class="menu-item" @click="goTo('/pages/admin/loan-review')">
                <text class="menu-icon">💳</text>
                <text class="menu-text">贷款审核</text>
                <view class="badge" v-if="pendingCount.loan > 0">
                    <text class="badge-text">{{ pendingCount.loan }}</text>
                </view>
                <text class="menu-arrow">›</text>
            </view>
        </view>
        
        <view class="menu-list">
            <view class="menu-item">
                <text class="menu-icon">⚙️</text>
                <text class="menu-text">设置</text>
                <text class="menu-arrow">›</text>
            </view>
            <view class="menu-item">
                <text class="menu-icon">❓</text>
                <text class="menu-text">帮助与反馈</text>
                <text class="menu-arrow">›</text>
            </view>
            <view class="menu-item" @click="handleLogout">
                <text class="menu-icon">🚪</text>
                <text class="menu-text logout">退出登录</text>
                <text class="menu-arrow">›</text>
            </view>
        </view>
    </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'

const username = ref('用户')
const role = ref('')

const isAdmin = computed(() => role.value === 'admin')

const stats = ref({
    scholarship: 2,
    leave: 5,
    loan: 1
})

const pendingCount = ref({
    scholarship: 3,
    leave: 2,
    loan: 1
})

const goTo = (url) => {
    uni.navigateTo({ url })
}

const handleLogout = () => {
    uni.showModal({
        title: '确认退出',
        content: '确定要退出登录吗？',
        success: (res) => {
            if (res.confirm) {
                uni.removeStorageSync('token')
                uni.removeStorageSync('role')
                uni.removeStorageSync('username')
                uni.reLaunch({
                    url: '/pages/login/login'
                })
            }
        }
    })
}

onMounted(() => {
    username.value = uni.getStorageSync('username') || '用户'
    role.value = uni.getStorageSync('role') || 'student'
})
</script>

<style scoped>
.container {
    min-height: 100vh;
    background: #f5f7fa;
    padding-bottom: 40rpx;
}

.header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 60rpx 40rpx;
    display: flex;
    align-items: center;
}

.avatar {
    width: 120rpx;
    height: 120rpx;
    background: rgba(255, 255, 255, 0.2);
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 30rpx;
}

.avatar-icon {
    font-size: 60rpx;
}

.user-info {
    flex: 1;
}

.username {
    display: block;
    font-size: 40rpx;
    color: #fff;
    font-weight: bold;
    margin-bottom: 10rpx;
}

.role {
    font-size: 26rpx;
    color: rgba(255, 255, 255, 0.8);
}

.stats-card {
    background: #fff;
    border-radius: 20rpx;
    margin: -30rpx 20rpx 30rpx;
    padding: 40rpx 20rpx;
    display: flex;
    box-shadow: 0 4rpx 20rpx rgba(0, 0, 0, 0.1);
}

.stat-item {
    flex: 1;
    text-align: center;
}

.stat-value {
    display: block;
    font-size: 44rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 8rpx;
}

.stat-label {
    font-size: 24rpx;
    color: #999;
}

.menu-list {
    background: #fff;
    margin: 0 20rpx 20rpx;
    border-radius: 20rpx;
    overflow: hidden;
}

.menu-header {
    padding: 20rpx 30rpx 10rpx;
}

.menu-title {
    font-size: 24rpx;
    color: #999;
}

.menu-item {
    display: flex;
    align-items: center;
    padding: 30rpx;
    border-bottom: 1rpx solid #f5f7fa;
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

.menu-text.logout {
    color: #f56c6c;
}

.badge {
    background: #f56c6c;
    border-radius: 20rpx;
    padding: 4rpx 12rpx;
    margin-right: 10rpx;
}

.badge-text {
    font-size: 22rpx;
    color: #fff;
}

.menu-arrow {
    font-size: 32rpx;
    color: #ccc;
}
</style>
