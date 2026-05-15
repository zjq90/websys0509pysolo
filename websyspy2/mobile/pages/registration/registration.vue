<template>
    <view class="container">
        <view class="card">
            <view class="card-title">学期注册</view>
            
            <view class="form-item">
                <text class="label">学年</text>
                <picker mode="selector" :range="academicYears" v-model="form.academicYear" @change="onYearChange">
                    <view class="picker">
                        {{ form.academicYear || '请选择学年' }}
                    </view>
                </picker>
            </view>

            <view class="form-item">
                <text class="label">学期</text>
                <picker mode="selector" :range="semesters" v-model="form.semester" @change="onSemesterChange">
                    <view class="picker">
                        {{ form.semester || '请选择学期' }}
                    </view>
                </picker>
            </view>

            <view class="status-info">
                <view class="status-item">
                    <text class="status-label">缴费状态</text>
                    <text class="tag tag-success">已缴费</text>
                </view>
            </view>

            <button class="submit-btn" @click="handleSubmit" :loading="loading">
                提交注册
            </button>
        </view>

        <view class="card">
            <view class="card-title">注册记录</view>
            <view class="record-list">
                <view class="record-item" v-for="(item, index) in records" :key="index">
                    <view class="record-info">
                        <text class="record-title">{{ item.academicYear }} {{ item.semester }}</text>
                        <text class="record-time">{{ item.time }}</text>
                    </view>
                    <text class="tag tag-success">{{ item.status }}</text>
                </view>
                <view class="empty" v-if="records.length === 0">
                    <text>暂无注册记录</text>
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
                academicYear: '',
                semester: ''
            },
            academicYears: ['2023-2024', '2024-2025', '2025-2026'],
            semesters: ['第一学期', '第二学期'],
            loading: false,
            records: [
                { academicYear: '2023-2024', semester: '第一学期', time: '2023-09-01 10:30', status: '已注册' },
                { academicYear: '2023-2024', semester: '第二学期', time: '2024-02-20 14:15', status: '已注册' }
            ]
        }
    },
    methods: {
        onYearChange(e) {
            this.form.academicYear = this.academicYears[e.detail.value]
        },
        onSemesterChange(e) {
            this.form.semester = this.semesters[e.detail.value]
        },
        handleSubmit() {
            if (!this.form.academicYear || !this.form.semester) {
                uni.showToast({
                    title: '请选择学年和学期',
                    icon: 'none'
                })
                return
            }
            
            this.loading = true
            setTimeout(() => {
                this.records.unshift({
                    academicYear: this.form.academicYear,
                    semester: this.form.semester,
                    time: new Date().toLocaleString(),
                    status: '已注册'
                })
                this.loading = false
                uni.showToast({
                    title: '注册成功',
                    icon: 'success'
                })
                this.form.academicYear = ''
                this.form.semester = ''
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

.status-info {
    background: #f0f9eb;
    border-radius: 12rpx;
    padding: 24rpx;
    margin-bottom: 30rpx;
}

.status-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.status-label {
    font-size: 28rpx;
    color: #606266;
}

.tag {
    padding: 8rpx 20rpx;
    border-radius: 8rpx;
    font-size: 24rpx;
}

.tag-success {
    background: #e1f3d8;
    color: #67c23a;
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
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
}

.record-title {
    display: block;
    font-size: 28rpx;
    color: #303133;
    margin-bottom: 8rpx;
}

.record-time {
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
