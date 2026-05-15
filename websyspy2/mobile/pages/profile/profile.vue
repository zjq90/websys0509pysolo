<template>
    <view class="container">
        <view class="profile-header">
            <view class="avatar">
                <text>{{ studentInfo.name ? studentInfo.name.charAt(0) : 'U' }}</text>
            </view>
            <view class="profile-info">
                <text class="name">{{ studentInfo.name || '学生姓名' }}</text>
                <text class="student-id">学号：{{ studentInfo.student_id || '-' }}</text>
                <view class="status-tags">
                    <text class="tag" :class="studentInfo.is_registered ? 'tag-success' : 'tag-warning'">
                        {{ studentInfo.is_registered ? '已注册' : '未注册' }}
                    </text>
                    <text class="tag" :class="studentInfo.is_paid ? 'tag-success' : 'tag-danger'">
                        {{ studentInfo.is_paid ? '已缴费' : '未缴费' }}
                    </text>
                </view>
            </view>
        </view>

        <view class="info-section">
            <view class="section-title">基本信息</view>
            <view class="info-list">
                <view class="info-item">
                    <text class="label">学院</text>
                    <text class="value">{{ studentInfo.college || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">专业</text>
                    <text class="value">{{ studentInfo.major || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">导师</text>
                    <text class="value">{{ studentInfo.tutor || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">班级</text>
                    <text class="value">{{ studentInfo.class_name || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">年级</text>
                    <text class="value">{{ studentInfo.grade || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">学生类型</text>
                    <text class="value">{{ studentInfo.student_type || '-' }}</text>
                </view>
            </view>
        </view>

        <view class="info-section">
            <view class="section-title">个人信息</view>
            <view class="info-list">
                <view class="info-item">
                    <text class="label">性别</text>
                    <text class="value">{{ studentInfo.gender || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">民族</text>
                    <text class="value">{{ studentInfo.ethnicity || '-' }}</text>
                </view>
                <view class="info-item">
                    <text class="label">籍贯</text>
                    <text class="value">{{ studentInfo.native_place || '-' }}</text>
                </view>
            </view>
        </view>

        <view class="logout-section">
            <button class="logout-btn" @click="handleLogout">退出登录</button>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            studentInfo: {
                name: '张三',
                student_id: '2024001',
                college: '计算机学院',
                major: '计算机科学与技术',
                tutor: '李教授',
                class_name: '计硕2401班',
                grade: '2024级',
                student_type: '硕士',
                gender: '男',
                ethnicity: '汉族',
                native_place: '北京市',
                is_registered: true,
                is_paid: true
            }
        }
    },
    methods: {
        handleLogout() {
            uni.showModal({
                title: '提示',
                content: '确定要退出登录吗？',
                success: (res) => {
                    if (res.confirm) {
                        uni.removeStorageSync('token')
                        uni.removeStorageSync('user')
                        uni.redirectTo({
                            url: '/pages/login/login'
                        })
                    }
                }
            })
        }
    }
}
</script>

<style scoped>
.container {
    padding: 20rpx;
    padding-bottom: 40rpx;
}

.profile-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20rpx;
    padding: 40rpx;
    display: flex;
    align-items: center;
    margin-bottom: 30rpx;
}

.avatar {
    width: 120rpx;
    height: 120rpx;
    border-radius: 50%;
    background: rgba(255, 255, 255, 0.2);
    display: flex;
    align-items: center;
    justify-content: center;
    margin-right: 30rpx;
}

.avatar text {
    font-size: 48rpx;
    color: #fff;
    font-weight: bold;
}

.profile-info {
    flex: 1;
}

.name {
    display: block;
    font-size: 36rpx;
    color: #fff;
    font-weight: 500;
    margin-bottom: 8rpx;
}

.student-id {
    display: block;
    font-size: 24rpx;
    color: rgba(255, 255, 255, 0.8);
    margin-bottom: 16rpx;
}

.status-tags {
    display: flex;
    gap: 16rpx;
}

.tag {
    padding: 6rpx 16rpx;
    border-radius: 8rpx;
    font-size: 20rpx;
}

.tag-success {
    background: rgba(103, 194, 58, 0.2);
    color: #67c23a;
}

.tag-warning {
    background: rgba(230, 162, 60, 0.2);
    color: #e6a23c;
}

.tag-danger {
    background: rgba(245, 108, 108, 0.2);
    color: #f56c6c;
}

.info-section {
    background: #fff;
    border-radius: 16rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
}

.section-title {
    font-size: 32rpx;
    font-weight: 500;
    color: #303133;
    margin-bottom: 20rpx;
    padding-bottom: 16rpx;
    border-bottom: 2rpx solid #f0f0f0;
}

.info-list {
    display: flex;
    flex-direction: column;
    gap: 24rpx;
}

.info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.label {
    font-size: 28rpx;
    color: #909399;
}

.value {
    font-size: 28rpx;
    color: #303133;
}

.logout-section {
    margin-top: 40rpx;
}

.logout-btn {
    width: 100%;
    height: 88rpx;
    line-height: 88rpx;
    background: #f56c6c;
    color: #fff;
    border: none;
    border-radius: 12rpx;
    font-size: 30rpx;
}
</style>
