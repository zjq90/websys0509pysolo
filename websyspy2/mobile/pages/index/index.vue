<template>
    <view class="container">
        <view class="header-card">
            <view class="user-info">
                <view class="avatar">
                    <text>{{ userInfo.name ? userInfo.name.charAt(0) : 'U' }}</text>
                </view>
                <view class="user-detail">
                    <text class="user-name">{{ userInfo.name || '用户' }}</text>
                    <text class="user-role">{{ userInfo.role === 'admin' ? '管理员' : '学生' }}</text>
                </view>
            </view>
        </view>

        <view class="stats-row" v-if="userInfo.role === 'admin'">
            <view class="stat-item" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">
                <text class="stat-value">{{ statistics.total_students || 0 }}</text>
                <text class="stat-label">学生总数</text>
            </view>
            <view class="stat-item" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                <text class="stat-value">{{ statistics.registered || 0 }}</text>
                <text class="stat-label">已注册</text>
            </view>
        </view>

        <view class="stats-row" v-if="userInfo.role === 'admin'">
            <view class="stat-item" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                <text class="stat-value">{{ statistics.paid || 0 }}</text>
                <text class="stat-label">已缴费</text>
            </view>
            <view class="stat-item" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                <text class="stat-value">{{ statistics.arrears || 0 }}</text>
                <text class="stat-label">欠费人数</text>
            </view>
        </view>

        <view class="section-title">快捷功能</view>

        <view class="menu-grid">
            <view class="menu-item" @click="goToPage('/pages/registration/registration')">
                <view class="menu-icon" style="background: #409eff;">
                    <text>📝</text>
                </view>
                <text class="menu-text">学期注册</text>
            </view>
            <view class="menu-item" @click="goToPage('/pages/status/status')">
                <view class="menu-icon" style="background: #67c23a;">
                    <text>🔄</text>
                </view>
                <text class="menu-text">学籍变更</text>
            </view>
            <view class="menu-item" @click="goToPage('/pages/education/education')">
                <view class="menu-icon" style="background: #e6a23c;">
                    <text>🎓</text>
                </view>
                <text class="menu-text">学历信息</text>
            </view>
            <view class="menu-item" @click="goToPage('/pages/awards/awards')">
                <view class="menu-icon" style="background: #f56c6c;">
                    <text>🏆</text>
                </view>
                <text class="menu-text">获奖情况</text>
            </view>
            <view class="menu-item" @click="goToPage('/pages/papers/papers')">
                <view class="menu-icon" style="background: #909399;">
                    <text>📄</text>
                </view>
                <text class="menu-text">论文情况</text>
            </view>
            <view class="menu-item" @click="goToPage('/pages/profile/profile')">
                <view class="menu-icon" style="background: #67c23a;">
                    <text>👤</text>
                </view>
                <text class="menu-text">个人信息</text>
            </view>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            userInfo: {},
            statistics: {
                total_students: 0,
                registered: 0,
                paid: 0,
                arrears: 0
            }
        }
    },
    onLoad() {
        this.loadUserInfo()
    },
    onShow() {
        this.loadUserInfo()
    },
    methods: {
        loadUserInfo() {
            const user = uni.getStorageSync('user')
            if (user) {
                this.userInfo = user
            }
            if (user.role === 'admin') {
                this.statistics = {
                    total_students: 156,
                    registered: 142,
                    paid: 138,
                    arrears: 18
                }
            }
        },
        goToPage(url) {
            uni.navigateTo({ url: url })
        }
    }
}
</script>

<style scoped>
.container {
    padding: 20rpx;
    min-height: 100vh;
}

.header-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20rpx;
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
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.2);
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 30rpx;
}

.avatar text {
    font-size: 40rpx;
    color: #fff;
    font-weight: bold;
}

.user-detail {
    flex: 1;
}

.user-name {
    display: block;
    font-size: 36rpx;
    color: #fff;
    font-weight: 500;
    margin-bottom: 8rpx;
}

.user-role {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
}

.stats-row {
    display: flex;
    gap: 20rpx;
    margin-bottom: 20rpx;
}

.stat-item {
    flex: 1;
    border-radius: 16rpx;
    padding: 30rpx;
    text-align: center;
}

.stat-value {
    display: block;
    font-size: 48rpx;
    font-weight: bold;
    color: #fff;
    margin-bottom: 8rpx;
}

.stat-label {
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.9);
}

.section-title {
    font-size: 32rpx;
    font-weight: 500;
    color: #303133;
    margin: 30rpx 0 20rpx;
    padding-left: 10rpx;
    border-left: 6rpx solid #409eff;
}

.menu-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 20rpx;
}

.menu-item {
    width: calc(33.33% - 14rpx);
    background: #fff;
    border-radius: 16rpx;
    padding: 30rpx 20rpx;
    text-align: center;
    box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.menu-icon {
    width: 80rpx;
    height: 80rpx;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin: 0 auto 16rpx;
}

.menu-icon text {
    font-size: 36rpx;
}

.menu-text {
    font-size: 24rpx;
    color: #606266;
}
</style>
