<template>
    <view class="container">
        <view class="card">
            <view class="card-title">学历信息</view>
            <view class="record-list">
                <view class="record-item" v-for="(item, index) in records" :key="index">
                    <view class="record-header">
                        <text class="record-type">{{ item.educationType }}</text>
                        <text class="record-school">{{ item.school }}</text>
                    </view>
                    <view class="record-detail">
                        <text class="detail-item">专业：{{ item.major }}</text>
                        <text class="detail-item">学位：{{ item.degree }}</text>
                        <text class="detail-item">时间：{{ item.startDate }} ~ {{ item.endDate }}</text>
                    </view>
                </view>
                <view class="empty" v-if="records.length === 0">
                    <text>暂无学历信息</text>
                </view>
            </view>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            records: [
                {
                    educationType: '本科',
                    school: '清华大学',
                    major: '计算机科学与技术',
                    degree: '工学学士',
                    startDate: '2020-09',
                    endDate: '2024-06'
                },
                {
                    educationType: '硕士',
                    school: '北京大学',
                    major: '软件工程',
                    degree: '工学硕士',
                    startDate: '2024-09',
                    endDate: '2027-06'
                }
            ]
        }
    }
}
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.card {
    background: #fff;
    border-radius: 16rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
}

.card-title {
    font-size: 32rpx;
    font-weight: 500;
    color: #303133;
    margin-bottom: 30rpx;
    padding-bottom: 16rpx;
    border-bottom: 2rpx solid #f0f0f0;
}

.record-list {
    display: flex;
    flex-direction: column;
    gap: 20rpx;
}

.record-item {
    padding: 24rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
}

.record-header {
    margin-bottom: 16rpx;
}

.record-type {
    display: inline-block;
    padding: 6rpx 16rpx;
    background: #409eff;
    color: #fff;
    border-radius: 8rpx;
    font-size: 24rpx;
    margin-right: 16rpx;
}

.record-school {
    font-size: 30rpx;
    font-weight: 500;
    color: #303133;
}

.record-detail {
    display: flex;
    flex-direction: column;
    gap: 10rpx;
}

.detail-item {
    font-size: 26rpx;
    color: #606266;
}

.empty {
    text-align: center;
    padding: 60rpx;
    color: #909399;
    font-size: 28rpx;
}
</style>
