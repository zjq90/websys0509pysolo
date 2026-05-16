<template>
    <view class="container">
        <view class="config-card" v-for="config in loanConfigs" :key="config.id">
            <view class="config-header">
                <text class="year">{{ config.year }}年度</text>
                <view :class="['tag', config.is_active ? 'tag-success' : 'tag-info']">
                    {{ config.is_active ? '申请中' : '已截止' }}
                </view>
            </view>
            <view class="config-info">
                <view class="info-item">
                    <text class="info-label">申请时间</text>
                    <text class="info-value">{{ config.application_start }} 至 {{ config.application_end }}</text>
                </view>
                <view class="info-item">
                    <text class="info-label">最高贷款金额</text>
                    <text class="info-value highlight">¥ {{ config.max_amount }}</text>
                </view>
            </view>
            <text class="description">{{ config.description || '国家助学贷款申请说明' }}</text>
            <button 
                class="apply-btn" 
                @click="handleApply(config)"
                :disabled="!config.is_active"
            >
                {{ config.is_active ? '立即申请' : '已截止' }}
            </button>
        </view>
        
        <view class="section">
            <view class="section-header">
                <text class="section-title">我的申请记录</text>
            </view>
            <view class="card" v-for="app in myApplications" :key="app.id">
                <view class="app-header">
                    <text class="app-year">{{ app.config?.year }}年度</text>
                    <text :class="['tag', getStatusClass(app.status)]">{{ app.status }}</text>
                </view>
                <view class="app-info">
                    <text class="amount">贷款金额: ¥ {{ app.amount }}</text>
                    <text class="family-info">家庭年收入: ¥ {{ app.family_income || '未填写' }}</text>
                </view>
                <text class="reason">申请理由: {{ app.reason || '无' }}</text>
                <text class="apply-date">申请时间: {{ formatDate(app.application_date) }}</text>
                <view class="review-section" v-if="app.status !== '待审核'">
                    <text class="review-label">审核意见: {{ app.review_comment || '无' }}</text>
                </view>
            </view>
        </view>
        
        <view class="empty" v-if="myApplications.length === 0">
            <text class="empty-icon">💰</text>
            <text class="empty-text">暂无贷款申请</text>
        </view>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const loanConfigs = ref([])
const myApplications = ref([])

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

const mockConfigs = [
    {
        id: 1,
        year: '2024',
        is_active: true,
        application_start: '2024-09-01',
        application_end: '2024-11-30',
        max_amount: 12000,
        description: '国家助学贷款是由政府主导、财政贴息，银行、教育行政部门与高校共同操作的专门帮助高校贫困家庭学生的银行贷款。'
    },
    {
        id: 2,
        year: '2023',
        is_active: false,
        application_start: '2023-09-01',
        application_end: '2023-11-30',
        max_amount: 12000,
        description: '2023年度国家助学贷款申请已截止。'
    }
]

const mockApplications = [
    {
        id: 1,
        config: { year: '2024' },
        amount: 12000,
        family_income: 30000,
        reason: '家庭经济困难，需要贷款支付学费和生活费',
        status: '待审核',
        application_date: '2024-11-01T10:00:00'
    }
]

const loadConfigs = async () => {
    try {
        const data = await api.getLoanConfigs()
        loanConfigs.value = data
    } catch (e) {
        console.error(e)
        loanConfigs.value = mockConfigs
    }
}

const loadMyApplications = async () => {
    try {
        const data = await api.getLoanApplications()
        myApplications.value = data
    } catch (e) {
        console.error(e)
        myApplications.value = mockApplications
    }
}

const handleApply = (config) => {
    if (!config.is_active) {
        uni.showToast({ title: '该年度贷款申请已截止', icon: 'none' })
        return
    }
    uni.navigateTo({
        url: `/pages/loan/apply?configId=${config.id}&year=${config.year}&maxAmount=${config.max_amount}`
    })
}

onMounted(() => {
    loadConfigs()
    loadMyApplications()
})
</script>

<style scoped>
.container {
    padding: 20rpx;
}

.config-card {
    background: #fff;
    border-radius: 20rpx;
    padding: 30rpx;
    margin-bottom: 20rpx;
    box-shadow: 0 4rpx 16rpx rgba(0, 0, 0, 0.06);
}

.config-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 20rpx;
}

.year {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.config-info {
    margin-bottom: 20rpx;
}

.info-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 16rpx 0;
    border-bottom: 1rpx solid #f5f7fa;
}

.info-item:last-child {
    border-bottom: none;
}

.info-label {
    font-size: 26rpx;
    color: #666;
}

.info-value {
    font-size: 26rpx;
    color: #333;
}

.info-value.highlight {
    color: #f56c6c;
    font-weight: bold;
}

.description {
    display: block;
    font-size: 24rpx;
    color: #999;
    line-height: 1.6;
    margin-bottom: 20rpx;
}

.apply-btn {
    width: 100%;
    height: 80rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    border: none;
    border-radius: 40rpx;
    font-size: 28rpx;
    font-weight: bold;
}

.apply-btn[disabled] {
    background: #ccc;
}

.section {
    margin-top: 20rpx;
}

.section-header {
    margin-bottom: 20rpx;
}

.section-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.app-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16rpx;
}

.app-year {
    font-size: 28rpx;
    font-weight: bold;
    color: #333;
}

.app-info {
    margin-bottom: 12rpx;
}

.amount {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.family-info {
    font-size: 24rpx;
    color: #999;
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
    margin-top: 12rpx;
    padding-top: 12rpx;
    border-top: 1rpx solid #eee;
}

.review-label {
    font-size: 24rpx;
    color: #666;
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
