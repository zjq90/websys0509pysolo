<template>
    <view class="container">
        <view class="card">
            <view class="card-title">论文情况</view>
            <view class="record-list">
                <view class="record-item" v-for="(item, index) in papers" :key="index">
                    <view class="record-header">
                        <text class="record-type" :class="getTypeClass(item.type)">{{ item.type }}</text>
                        <text class="record-order">{{ item.order }}作者</text>
                    </view>
                    <text class="record-title">{{ item.title }}</text>
                    <view class="record-detail">
                        <text class="detail-item">期刊：{{ item.journal }}</text>
                        <text class="detail-item">发表时间：{{ item.publishDate }}</text>
                    </view>
                </view>
                <view class="empty" v-if="papers.length === 0">
                    <text>暂无论文记录</text>
                </view>
            </view>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            papers: [
                {
                    title: '基于深度学习的图像识别研究',
                    type: 'EI',
                    order: '第一',
                    journal: '计算机学报',
                    publishDate: '2024-06-15'
                },
                {
                    title: '自然语言处理技术进展综述',
                    type: '核心期刊',
                    order: '第二',
                    journal: '中文信息学报',
                    publishDate: '2024-08-20'
                },
                {
                    title: '基于Transformer的机器翻译优化方法',
                    type: 'SCI',
                    order: '通讯',
                    journal: 'IEEE Transactions on Neural Networks',
                    publishDate: '2024-11-05'
                }
            ]
        }
    },
    methods: {
        getTypeClass(type) {
            const map = {
                'SCI': 'type-sci',
                'EI': 'type-ei',
                '核心期刊': 'type-core',
                '会议': 'type-conference'
            }
            return map[type] || 'type-core'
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
    margin-bottom: 12rpx;
    display: flex;
    align-items: center;
    gap: 16rpx;
}

.record-type {
    padding: 6rpx 16rpx;
    border-radius: 8rpx;
    font-size: 22rpx;
    color: #fff;
}

.type-sci {
    background: linear-gradient(135deg, #9b59b6 0%, #8e44ad 100%);
}

.type-ei {
    background: linear-gradient(135deg, #3498db 0%, #2980b9 100%);
}

.type-core {
    background: linear-gradient(135deg, #1abc9c 0%, #16a085 100%);
}

.type-conference {
    background: linear-gradient(135deg, #e67e22 0%, #d35400 100%);
}

.record-order {
    font-size: 24rpx;
    color: #606266;
    padding: 4rpx 12rpx;
    background: #e4e7ed;
    border-radius: 6rpx;
}

.record-title {
    display: block;
    font-size: 28rpx;
    font-weight: 500;
    color: #303133;
    margin-bottom: 12rpx;
    line-height: 1.5;
}

.record-detail {
    display: flex;
    flex-direction: column;
    gap: 8rpx;
}

.detail-item {
    font-size: 24rpx;
    color: #909399;
}

.empty {
    text-align: center;
    padding: 60rpx;
    color: #909399;
    font-size: 28rpx;
}
</style>
