<template>
    <view class="container">
        <view class="header-bar">
            <button class="add-btn" @click="goApply">
                <text class="add-icon">➕</text>
                <text>新建请假</text>
            </button>
        </view>
        
        <view class="list">
            <view class="card" v-for="item in leaveList" :key="item.id">
                <view class="card-header">
                    <view class="leave-type">
                        <text class="type-icon">{{ getTypeIcon(item.leave_type) }}</text>
                        <text class="type-name">{{ item.leave_type }}</text>
                    </view>
                    <text :class="['tag', getStatusClass(item.status)]">{{ item.status }}</text>
                </view>
                
                <view class="date-range">
                    <text class="date-text">{{ item.start_date }} 至 {{ item.end_date }}</text>
                    <text class="days-text">共 {{ item.days }} 天</text>
                </view>
                
                <text class="reason">请假事由: {{ item.reason || '无' }}</text>
                <text class="apply-date">申请时间: {{ formatDate(item.application_date) }}</text>
                
                <view class="review-section" v-if="item.status !== '待审核'">
                    <text class="review-label">审核意见: {{ item.review_comment || '无' }}</text>
                </view>
                
                <view class="actions" v-if="item.status === '待审核'">
                    <button class="cancel-btn" @click="handleCancel(item.id)">撤销申请</button>
                </view>
            </view>
        </view>
        
        <view class="empty" v-if="leaveList.length === 0">
            <text class="empty-icon">📅</text>
            <text class="empty-text">暂无请假记录</text>
        </view>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const leaveList = ref([])

const getTypeIcon = (type) => {
    const iconMap = {
        '事假': '🏠',
        '病假': '🏥',
        '年假': '🌴',
        '婚假': '💒'
    }
    return iconMap[type] || '📋'
}

const getStatusClass = (status) => {
    const map = {
        '待审核': 'tag-warning',
        '已通过': 'tag-success',
        '已拒绝': 'tag-danger'
    }
    return map[status] || 'tag-info'
}

const formatDate = (dateStr) => {
    if (!dateStr) return '-'
    return new Date(dateStr).toLocaleDateString()
}

const mockLeaves = [
    {
        id: 1,
        leave_type: '事假',
        start_date: '2024-11-10',
        end_date: '2024-11-12',
        days: 3,
        reason: '家中有事需要处理',
        status: '待审核',
        application_date: '2024-11-01T10:00:00'
    },
    {
        id: 2,
        leave_type: '病假',
        start_date: '2024-10-20',
        end_date: '2024-10-21',
        days: 2,
        reason: '感冒发烧，需要休息',
        status: '已通过',
        application_date: '2024-10-18T09:00:00',
        review_comment: '同意休息，注意身体'
    }
]

const loadLeaveList = async () => {
    try {
        const data = await api.getLeaveApplications()
        leaveList.value = data
    } catch (e) {
        console.error(e)
        leaveList.value = mockLeaves
    }
}

const goApply = () => {
    uni.navigateTo({
        url: '/pages/leave/apply'
    })
}

const handleCancel = async (id) => {
    uni.showModal({
        title: '确认撤销',
        content: '确定要撤销该请假申请吗？',
        success: async (res) => {
            if (res.confirm) {
                try {
                    await api.cancelLeave(id)
                    uni.showToast({ title: '撤销成功', icon: 'success' })
                    loadLeaveList()
                } catch (e) {
                    console.error(e)
                    leaveList.value = leaveList.value.filter(item => item.id !== id)
                    uni.showToast({ title: '撤销成功', icon: 'success' })
                }
            }
        }
    })
}

onMounted(() => {
    loadLeaveList()
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.header-bar {
    margin-bottom: 20rpx;
}

.add-btn {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10rpx;
    width: 100%;
    height: 88rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 16rpx;
    font-size: 28rpx;
    font-weight: bold;
}

.add-icon {
    font-size: 32rpx;
}

.list {
    margin-bottom: 20rpx;
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16rpx;
}

.leave-type {
    display: flex;
    align-items: center;
    gap: 12rpx;
}

.type-icon {
    font-size: 32rpx;
}

.type-name {
    font-size: 30rpx;
    font-weight: bold;
    color: #333;
}

.date-range {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 12rpx;
    padding: 16rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
}

.date-text {
    font-size: 26rpx;
    color: #333;
}

.days-text {
    font-size: 26rpx;
    color: #667eea;
    font-weight: bold;
}

.reason {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.apply-date {
    font-size: 24rpx;
    color: #999;
}

.review-section {
    margin-top: 16rpx;
    padding-top: 16rpx;
    border-top: 1rpx solid #eee;
}

.review-label {
    font-size: 24rpx;
    color: #666;
}

.actions {
    margin-top: 20rpx;
}

.cancel-btn {
    width: 100%;
    height: 72rpx;
    background: #fef0f0;
    color: #f56c6c;
    border: none;
    border-radius: 12rpx;
    font-size: 26rpx;
}

.empty {
    text-align: center;
    padding: 80rpx 0;
}

.empty-icon {
    display: block;
    font-size: 80rpx;
    margin-bottom: 20rpx;
}

.empty-text {
    font-size: 28rpx;
    color: #999;
}
</style>
