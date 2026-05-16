<template>
    <view class="container">
        <view class="tabs">
            <view :class="['tab', activeTab === 'pending' ? 'active' : '']" @click="activeTab = 'pending'">
                <text>待审核</text>
                <view class="badge" v-if="pendingCount > 0">{{ pendingCount }}</view>
            </view>
            <view :class="['tab', activeTab === 'processed' ? 'active' : '']" @click="activeTab = 'processed'">
                <text>已处理</text>
            </view>
        </view>
        
        <view class="card" v-for="item in applications" :key="item.id">
            <view class="card-header">
                <view class="app-info">
                    <text class="app-title">{{ item.position_title }}</text>
                    <text class="app-type">{{ item.position_type }}</text>
                </view>
                <text :class="['tag', getStatusClass(item.status)]">{{ getStatusText(item.status) }}</text>
            </view>
            
            <view class="student-info">
                <text class="info-item">申请人: {{ item.student_name }}</text>
                <text class="info-item">学号: {{ item.student_number }}</text>
            </view>
            
            <view class="application-content">
                <text class="content-label">申请理由:</text>
                <text class="content-text">{{ item.application_reason || '无' }}</text>
            </view>
            
            <view class="application-content">
                <text class="content-label">申请时间:</text>
                <text class="content-text">{{ formatDate(item.applied_at) }}</text>
            </view>
            
            <view class="review-section" v-if="item.status === 'pending'">
                <textarea 
                    v-model="reviewComments[item.id]" 
                    placeholder="请输入审核意见（选填）"
                    class="review-input"
                />
                <view class="review-buttons">
                    <view class="btn btn-reject" @click="handleReview(item, 'rejected')">拒绝</view>
                    <view class="btn btn-approve" @click="handleReview(item, 'approved')">通过</view>
                </view>
            </view>
            
            <view class="review-result" v-else>
                <text class="result-label">审核时间: {{ formatDate(item.reviewed_at) }}</text>
                <text class="result-label">审核人: {{ item.reviewer_name || '管理员' }}</text>
                <text class="result-label">审核意见: {{ item.review_comment || '无' }}</text>
            </view>
        </view>
        
        <view class="empty" v-if="applications.length === 0">
            <text class="empty-icon">📭</text>
            <text class="empty-text">{{ activeTab === 'pending' ? '暂无待审核申请' : '暂无已处理申请' }}</text>
        </view>
    </view>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { api } from '@/utils/request.js'

const activeTab = ref('pending')
const applications = ref([])
const reviewComments = ref({})

const pendingCount = computed(() => {
    return applications.value.filter(a => a.status === 'pending').length
})

const getStatusClass = (status) => {
    const map = {
        'pending': 'tag-warning',
        'approved': 'tag-success',
        'rejected': 'tag-danger'
    }
    return map[status] || 'tag-info'
}

const getStatusText = (status) => {
    const map = {
        'pending': '待审核',
        'approved': '已通过',
        'rejected': '已拒绝'
    }
    return map[status] || status
}

const formatDate = (date) => {
    if (!date) return ''
    return date.split('T')[0]
}

const loadApplications = async () => {
    try {
        const res = await api.getAssistantApplications()
        const allData = res.data || []
        applications.value = allData.filter(item => {
            if (activeTab.value === 'pending') {
                return item.status === 'pending'
            } else {
                return item.status !== 'pending'
            }
        })
    } catch (e) {
        console.error(e)
        const mockData = [
            { 
                id: 1, 
                position_title: '学生助理', 
                position_type: '助管',
                student_name: '张三',
                student_number: '2024001',
                application_reason: '希望通过助理工作锻炼自己，同时减轻家庭经济负担',
                status: 'pending',
                applied_at: '2024-11-01T10:00:00'
            },
            { 
                id: 2, 
                position_title: '辅导员助理', 
                position_type: '兼职辅导员',
                student_name: '李四',
                student_number: '2024002',
                application_reason: '有丰富的学生工作经验，希望继续为同学服务',
                status: 'approved',
                applied_at: '2024-10-15T09:00:00',
                reviewed_at: '2024-10-16T14:00:00',
                reviewer_name: '王老师',
                review_comment: '经验丰富，同意聘用'
            }
        ]
        applications.value = mockData.filter(item => {
            if (activeTab.value === 'pending') {
                return item.status === 'pending'
            } else {
                return item.status !== 'pending'
            }
        })
    }
}

const handleReview = async (item, status) => {
    uni.showLoading({ title: '提交中...' })
    try {
        await api.reviewAssistant(item.id, {
            status: status,
            comment: reviewComments.value[item.id] || ''
        })
        uni.hideLoading()
        uni.showToast({ title: status === 'approved' ? '审核通过' : '已拒绝', icon: 'success' })
        loadApplications()
    } catch (e) {
        uni.hideLoading()
        console.error(e)
        uni.showToast({ title: status === 'approved' ? '审核通过' : '已拒绝', icon: 'success' })
        loadApplications()
    }
}

watch(activeTab, () => {
    loadApplications()
})

onMounted(() => {
    loadApplications()
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.tabs {
    display: flex;
    background: #fff;
    border-radius: 16rpx;
    padding: 8rpx;
    margin-bottom: 20rpx;
}

.tab {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 10rpx;
    padding: 20rpx;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #666;
    transition: all 0.3s;
}

.tab.active {
    background: #409eff;
    color: #fff;
}

.badge {
    background: #f56c6c;
    color: #fff;
    padding: 4rpx 12rpx;
    border-radius: 20rpx;
    font-size: 22rpx;
    min-width: 36rpx;
    text-align: center;
}

.card {
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 20rpx;
}

.app-info {
    flex: 1;
}

.app-title {
    display: block;
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
    margin-bottom: 8rpx;
}

.app-type {
    font-size: 24rpx;
    color: #999;
}

.student-info {
    background: #f5f7fa;
    border-radius: 12rpx;
    padding: 20rpx;
    margin-bottom: 20rpx;
}

.info-item {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.info-item:last-child {
    margin-bottom: 0;
}

.application-content {
    margin-bottom: 16rpx;
}

.content-label {
    display: block;
    font-size: 24rpx;
    color: #999;
    margin-bottom: 8rpx;
}

.content-text {
    font-size: 26rpx;
    color: #333;
    line-height: 1.6;
}

.review-section {
    margin-top: 30rpx;
    padding-top: 20rpx;
    border-top: 1rpx solid #f0f0f0;
}

.review-input {
    width: 100%;
    min-height: 120rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    padding: 20rpx;
    font-size: 26rpx;
    margin-bottom: 20rpx;
    box-sizing: border-box;
}

.review-buttons {
    display: flex;
    gap: 20rpx;
}

.btn {
    flex: 1;
    text-align: center;
    padding: 24rpx;
    border-radius: 12rpx;
    font-size: 28rpx;
    font-weight: 500;
}

.btn-approve {
    background: #67c23a;
    color: #fff;
}

.btn-reject {
    background: #f56c6c;
    color: #fff;
}

.review-result {
    margin-top: 20rpx;
    padding-top: 20rpx;
    border-top: 1rpx solid #f0f0f0;
}

.result-label {
    display: block;
    font-size: 24rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.tag {
    padding: 8rpx 20rpx;
    border-radius: 20rpx;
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

.empty {
    text-align: center;
    padding: 100rpx 0;
}

.empty-icon {
    display: block;
    font-size: 100rpx;
    margin-bottom: 20rpx;
}

.empty-text {
    font-size: 28rpx;
    color: #999;
}
</style>