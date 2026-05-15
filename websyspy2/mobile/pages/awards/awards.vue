<template>
    <view class="container">
        <view class="card">
            <view class="card-title">获奖情况</view>
            <view class="record-list">
                <view class="record-item" v-for="(item, index) in awards" :key="index">
                    <view class="record-header">
                        <text class="record-level" :class="getLevelClass(item.level)">{{ item.level }}</text>
                        <text class="record-name">{{ item.name }}</text>
                    </view>
                    <view class="record-detail">
                        <text class="detail-item">颁发单位：{{ item.organization }}</text>
                        <text class="detail-item">获奖时间：{{ item.date }}</text>
                    </view>
                </view>
                <view class="empty" v-if="awards.length === 0">
                    <text>暂无获奖记录</text>
                </view>
            </view>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            awards: [
                {
                    name: '国家奖学金',
                    level: '国家级',
                    organization: '教育部',
                    date: '2024-10-15'
                },
                {
                    name: '优秀研究生',
                    level: '校级',
                    organization: '北京大学研究生院',
                    date: '2024-05-20'
                },
                {
                    name: '学业一等奖学金',
                    level: '院级',
                    organization: '计算机学院',
                    date: '2023-12-10'
                }
            ]
        }
    },
    methods: {
        getLevelClass(level) {
            const map = {
                '国家级': 'level-national',
                '省级': 'level-provincial',
                '校级': 'level-school',
                '院级': 'level-college'
            }
            return map[level] || 'level-school'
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
    display: flex;
    align-items: center;
    gap: 16rpx;
}

.record-level {
    padding: 6rpx 16rpx;
    border-radius: 8rpx;
    font-size: 24rpx;
    color: #fff;
}

.level-national {
    background: linear-gradient(135deg, #f56c6c 0%, #e74c3c 100%);
}

.level-provincial {
    background: linear-gradient(135deg, #e6a23c 0%, #f39c12 100%);
}

.level-school {
    background: linear-gradient(135deg, #409eff 0%, #3498db 100%);
}

.level-college {
    background: linear-gradient(135deg, #67c23a 0%, #27ae60 100%);
}

.record-name {
    font-size: 30rpx;
    font-weight: 500;
    color: #303133;
    flex: 1;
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
