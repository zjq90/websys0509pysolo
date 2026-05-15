<template>
    <view class="container">
        <view class="card">
            <view class="card-title">学籍变更申请</view>
            
            <view class="form-item">
                <text class="label">变更类型</text>
                <picker mode="selector" :range="changeTypes" v-model="form.changeType" @change="onTypeChange">
                    <view class="picker">
                        {{ form.changeType || '请选择变更类型' }}
                    </view>
                </picker>
            </view>

            <view class="form-item">
                <text class="label">申请原因</text>
                <textarea 
                    class="textarea" 
                    v-model="form.reason" 
                    placeholder="请详细说明申请原因"
                    maxlength="500"
                />
            </view>

            <button class="submit-btn" @click="handleSubmit" :loading="loading">
                提交申请
            </button>
        </view>

        <view class="card">
            <view class="card-title">申请记录</view>
            <view class="record-list">
                <view class="record-item" v-for="(item, index) in records" :key="index">
                    <view class="record-header">
                        <text class="record-type">{{ item.changeType }}</text>
                        <text class="tag" :class="getStatusClass(item.status)">{{ item.status }}</text>
                    </view>
                    <text class="record-reason">申请原因：{{ item.reason }}</text>
                    <text class="record-time">申请时间：{{ item.time }}</text>
                    <text class="record-approve" v-if="item.approveTime">
                        审核时间：{{ item.approveTime }}
                    </text>
                </view>
                <view class="empty" v-if="records.length === 0">
                    <text>暂无申请记录</text>
                </view>
            </view>
        </view>
    </view>
</template>

<script>
export default {
    data() {
        return {
            form: {
                changeType: '',
                reason: ''
            },
            changeTypes: ['休学', '复学', '转学', '退学', '专业调整'],
            loading: false,
            records: [
                {
                    changeType: '专业调整',
                    reason: '个人职业规划调整，希望从计算机科学与技术专业转到软件工程专业',
                    status: '已通过',
                    time: '2024-03-15 10:30',
                    approveTime: '2024-03-16 14:20'
                },
                {
                    changeType: '休学',
                    reason: '因个人健康原因，需要休学半年进行治疗和休养',
                    status: '待审核',
                    time: '2024-09-10 09:15',
                    approveTime: ''
                }
            ]
        }
    },
    methods: {
        onTypeChange(e) {
            this.form.changeType = this.changeTypes[e.detail.value]
        },
        getStatusClass(status) {
            const map = {
                '待审核': 'tag-warning',
                '已通过': 'tag-success',
                '已拒绝': 'tag-danger'
            }
            return map[status] || 'tag-warning'
        },
        handleSubmit() {
            if (!this.form.changeType) {
                uni.showToast({
                    title: '请选择变更类型',
                    icon: 'none'
                })
                return
            }
            if (!this.form.reason.trim()) {
                uni.showToast({
                    title: '请填写申请原因',
                    icon: 'none'
                })
                return
            }
            
            this.loading = true
            setTimeout(() => {
                this.records.unshift({
                    changeType: this.form.changeType,
                    reason: this.form.reason,
                    status: '待审核',
                    time: new Date().toLocaleString(),
                    approveTime: ''
                })
                this.loading = false
                uni.showToast({
                    title: '申请提交成功',
                    icon: 'success'
                })
                this.form.changeType = ''
                this.form.reason = ''
            }, 1000)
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

.form-item {
    margin-bottom: 30rpx;
}

.label {
    display: block;
    font-size: 28rpx;
    color: #606266;
    margin-bottom: 16rpx;
}

.picker {
    height: 80rpx;
    line-height: 80rpx;
    padding: 0 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #303133;
}

.textarea {
    width: 100%;
    min-height: 200rpx;
    padding: 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    box-sizing: border-box;
}

.submit-btn {
    width: 100%;
    height: 88rpx;
    line-height: 88rpx;
    background: #409eff;
    color: #fff;
    border: none;
    border-radius: 12rpx;
    font-size: 30rpx;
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
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16rpx;
}

.record-type {
    font-size: 30rpx;
    font-weight: 500;
    color: #303133;
}

.tag {
    padding: 8rpx 20rpx;
    border-radius: 8rpx;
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

.record-reason {
    display: block;
    font-size: 26rpx;
    color: #606266;
    margin-bottom: 12rpx;
    line-height: 1.6;
}

.record-time,
.record-approve {
    display: block;
    font-size: 24rpx;
    color: #909399;
    margin-top: 8rpx;
}

.empty {
    text-align: center;
    padding: 60rpx;
    color: #909399;
    font-size: 28rpx;
}
</style>
