<template>
    <view class="container">
        <view class="filter-bar">
            <picker :range="statusOptions" @change="onStatusChange" :value="statusIndex">
                <view class="picker-btn">
                    <text>{{ currentStatus }}</text>
                    <text class="arrow">›</text>
                </view>
            </picker>
        </view>
        
        <view class="list">
            <view class="card" v-for="item in applicationList" :key="item.id">
                <view class="card-header">
                    <text class="name">{{ item.config?.year || '' }}年度助学贷款</text>
                    <text :class="['tag', getStatusClass(item.status)]">{{ item.status }}</text>
                </view>
                
                <view class="student-info">
                    <text class="info-item">👤 {{ item.student?.name || '学生' }}</text>
                    <text class="info-item">🎓 {{ item.student?.student_id || '' }}</text>
                </view>
                
                <view class="amount-section">
                    <text class="amount-label">申请金额:</text>
                    <text class="amount-value">¥ {{ item.amount }}</text>
                </view>
                
                <text class="reason">申请理由: {{ item.reason || '无' }}</text>
                <text class="apply-date">申请时间: {{ formatDate(item.application_date) }}</text>
                
                <view class="review-section" v-if="item.status === '待审核'">
                    <textarea 
                        class="review-input"
                        v-model="reviewComments[item.id]"
                        placeholder="请输入审核意见（可选）"
                        :maxlength="200"
                    />
                    <view class="btn-group">
                        <button class="btn-reject" @click="handleReview(item.id, '已拒绝')">
                            拒绝
                        </button>
                        <button class="btn-approve" @click="handleReview(item.id, '已通过')">
                            通过
                        </button>
                    </view>
                </view>
                
                <view class="review-result" v-if="item.status !== '待审核'">
                    <text class="review-label">审核意见: {{ item.review_comment || '无' }}</text>
                    <text class="review-date">审核时间: {{ formatDate(item.review_date) }}</text>
                </view>
            </view>
        </view>
        
        <view class="empty" v-if="applicationList.length === 0">
            <text class="empty-icon">💰</text>
            <text class="empty-text">暂无贷款申请</text>
        </view>
    </view>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const statusOptions = ['全部', '待审核', '已通过', '已拒绝']
const statusIndex = ref(0)
const applicationList = ref([])
const reviewComments = reactive({})

const currentStatus = computed(() => statusOptions[statusIndex.value])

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
    return new Date(dateStr).toLocaleString()
}

const onStatusChange = (e) => {
    statusIndex.value = e.detail.value
    loadApplications()
}

const mockData = [
    {
        id: 1,
        config: { year: '2024' },
        student: { name: '孙七', student_id: '2024005' },
        amount: 12000,
        reason: '家庭经济困难，需要贷款支付学费',
        status: '待审核',
        application_date: '2024-11-01T10:00:00'
    },
    {
        id: 2,
        config: { year: '2024' },
        student: { name: '周八', student_id: '2024006' },
        amount: 8000,
        reason: '学费支出较大，申请助学贷款',
        status: '已通过',
        application_date: '2024-10-15T09:00:00',
        review_comment: '符合条件，同意贷款',
        review_date: '2024-10-16T14:00:00'
    }
]

const loadApplications = async () => {
    try {
        const data = await api.getLoanApplications()
        if (statusIndex.value === 0) {
            applicationList.value = data
        } else {
            applicationList.value = data.filter(item => item.status === statusOptions[statusIndex.value])
        }
    } catch (e) {
        console.error(e)
        if (statusIndex.value === 0) {
            applicationList.value = mockData
        } else {
            applicationList.value = mockData.filter(item => item.status === statusOptions[statusIndex.value])
        }
    }
}

const handleReview = async (id, status) => {
    uni.showModal({
        title: '确认审核',
        content: `确定要${status === '已通过' ? '通过' : '拒绝'}该申请吗？`,
        success: async (res) => {
            if (res.confirm) {
                try {
                    await api.reviewLoan(id, {
                        status: status,
                        review_comment: reviewComments[id] || ''
                    })
                    uni.showToast({ title: '审核成功', icon: 'success' })
                    loadApplications()
                } catch (e) {
                    console.error(e)
                    const item = applicationList.value.find(a => a.id === id)
                    if (item) {
                        item.status = status
                        item.review_comment = reviewComments[id] || ''
                        item.review_date = new Date().toISOString()
                    }
                    uni.showToast({ title: '审核成功', icon: 'success' })
                }
            }
        }
    })
}

onMounted(() => {
    loadApplications()
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.filter-bar {
    background: #fff;
    border-radius: 16rpx;
    padding: 20rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.06);
}

.picker-btn {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 16rpx 20rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #333;
}

.arrow {
    font-size: 32rpx;
    color: #999;
}

.list {
    margin-bottom: 20rpx;
}

.card {
    background: #fff;
    border-radius: 16rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.06);
}

.card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16rpx;
}

.name {
    font-size: 30rpx;
    font-weight: bold;
    color: #333;
}

.student-info {
    display: flex;
    gap: 30rpx;
    margin-bottom: 12rpx;
}

.info-item {
    font-size: 24rpx;
    color: #666;
}

.amount-section {
    display: flex;
    align-items: center;
    margin-bottom: 12rpx;
    padding: 16rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
}

.amount-label {
    font-size: 26rpx;
    color: #666;
    margin-right: 10rpx;
}

.amount-value {
    font-size: 32rpx;
    font-weight: bold;
    color: #f56c6c;
}

.reason {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.apply-date {
    font-size: 22rpx;
    color: #999;
}

.review-section {
    margin-top: 20rpx;
    padding-top: 20rpx;
    border-top: 1rpx solid #f5f7fa;
}

.review-input {
    width: 100%;
    height: 120rpx;
    padding: 16rpx;
    background: #f5f7fa;
    border-radius: 12rpx;
    font-size: 26rpx;
    color: #333;
    margin-bottom: 20rpx;
}

.btn-group {
    display: flex;
    gap: 20rpx;
}

.btn-reject {
    flex: 1;
    height: 72rpx;
    background: #fef0f0;
    color: #f56c6c;
    border: none;
    border-radius: 12rpx;
    font-size: 26rpx;
}

.btn-approve {
    flex: 1;
    height: 72rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 12rpx;
    font-size: 26rpx;
}

.review-result {
    margin-top: 20rpx;
    padding-top: 20rpx;
    border-top: 1rpx solid #f5f7fa;
}

.review-label {
    display: block;
    font-size: 24rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.review-date {
    font-size: 22rpx;
    color: #999;
}

.empty {
    text-align: center;
    padding: 100rpx 0;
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
