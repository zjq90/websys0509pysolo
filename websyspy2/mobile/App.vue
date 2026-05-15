<script>
export default {
    onLaunch: function() {
        console.log('App Launch')
        const token = uni.getStorageSync('token')
        if (token) {
            uni.switchTab({
                url: '/pages/index/index'
            })
        }
    },
    onShow: function() {
        console.log('App Show')
    },
    onHide: function() {
        console.log('App Hide')
    }
}
</script>

<style>
@import url('./common/uni.css');

page {
    background-color: #f5f7fa;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', sans-serif;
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
    background: #409eff;
    color: #fff;
    border-radius: 8rpx;
    border: none;
}

.btn-success {
    background: #67c23a;
    color: #fff;
    border-radius: 8rpx;
    border: none;
}

.btn-warning {
    background: #e6a23c;
    color: #fff;
    border-radius: 8rpx;
    border: none;
}

.btn-danger {
    background: #f56c6c;
    color: #fff;
    border-radius: 8rpx;
    border: none;
}

.tag-success {
    background: #f0f9eb;
    color: #67c23a;
    padding: 8rpx 16rpx;
    border-radius: 8rpx;
    font-size: 24rpx;
}

.tag-warning {
    background: #fdf6ec;
    color: #e6a23c;
    padding: 8rpx 16rpx;
    border-radius: 8rpx;
    font-size: 24rpx;
}

.tag-danger {
    background: #fef0f0;
    color: #f56c6c;
    padding: 8rpx 16rpx;
    border-radius: 8rpx;
    font-size: 24rpx;
}

.text-muted {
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
</style>
