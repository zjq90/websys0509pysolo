<script setup>
import { onLaunch, onShow, onHide } from '@dcloudio/uni-app'

onLaunch(() => {
    console.log('App Launch')
    const token = uni.getStorageSync('token')
    if (token) {
        uni.switchTab({
            url: '/pages/index/index'
        })
    }
})

onShow(() => {
    console.log('App Show')
})

onHide(() => {
    console.log('App Hide')
})
</script>

<style>
@import url('./common/uni.css');

page {
    background-color: #f5f7fa;
    font-size: 28rpx;
    color: #333;
}

.container {
    padding: 20rpx;
}

.card {
    background: #fff;
    border-radius: 16rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.08);
}

.btn-primary {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 50rpx;
    height: 88rpx;
    line-height: 88rpx;
    font-size: 32rpx;
}

.btn-success {
    background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    color: #fff;
    border: none;
    border-radius: 50rpx;
    height: 88rpx;
    line-height: 88rpx;
    font-size: 32rpx;
}

.btn-warning {
    background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
    color: #fff;
    border: none;
    border-radius: 50rpx;
    height: 88rpx;
    line-height: 88rpx;
    font-size: 32rpx;
}

.tag {
    display: inline-block;
    padding: 8rpx 20rpx;
    border-radius: 30rpx;
    font-size: 24rpx;
}

.tag-warning {
    background: #fdf6ec;
    color: #e6a23c;
}

.tag-success {
    background: #f0f9eb;
    color: #67c23a;
}

.tag-danger {
    background: #fef0f0;
    color: #f56c6c;
}

.tag-info {
    background: #f4f4f5;
    color: #909399;
}

.text-primary {
    color: #409eff;
}

.text-success {
    color: #67c23a;
}

.text-warning {
    color: #e6a23c;
}

.text-danger {
    color: #f56c6c;
}

.text-muted {
    color: #909399;
}

.flex {
    display: flex;
}

.flex-between {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.flex-center {
    display: flex;
    justify-content: center;
    align-items: center;
}

.flex-col {
    display: flex;
    flex-direction: column;
}
</style>
