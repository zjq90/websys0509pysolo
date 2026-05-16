<template>
    <view class="container">
        <view class="tabs">
            <view :class="['tab', activeTab === 'list' ? 'active' : '']" @click="activeTab = 'list'">
                <text>助学金类型</text>
            </view>
            <view :class="['tab', activeTab === 'my' ? 'active' : '']" @click="activeTab = 'my'">
                <text>我的申请</text>
            </view>
        </view>
        
        <view v-if="activeTab === 'list'">
            <view class="card" v-for="item in stipendList" :key="item.id" @click="goApply(item)">
                <view class="card-header">
                    <text class="card-title">{{ item.name }}</text>
                    <text class="card-amount">¥{{ item.amount }}</text>
                </view>
                <text class="card-desc">{{ item.description }}</text>
                <view class="card-footer">
                    <text class="card-date">申请截止: {{ item.deadline || '长期有效' }}</text>
                    <view class="btn-apply">申请</view>
                </view>
            </view>
            <view class="empty" v-if="stipendList.length === 0">
                <text class="empty-icon">📭</text>
                <text class="empty-text">暂无助学金类型</text>
            </view>
        </view>
        
        <view v-else>
            <view class="card" v-for="item in myApplications" :key="item.id">
                <view class="card-header">
                    <text class="card-title">{{ item.stipend_name }}</text>
                    <text :class="['tag', getStatusClass(item.status)]">{{ getStatusText(item.status) }}</text>
                </view>
                <text class="card-amount">¥{{ item.amount }}</text>
                <view class="card-footer">
                    <text class="card-date">申请时间: {{ formatDate(item.applied_at) }}</text>
                </view>
                <view class="review-section" v-if="item.status === 'approved' || item.status === 'rejected'">
                    <text class="review-label">审核意见:</text>
                    <text class="review-content">{{ item.review_comment || '无' }}</text>
                </view>
            </view>
            <view class="empty" v-if="myApplications.length === 0">
                <text class="empty-icon">📭</text>
                <text class="empty-text">暂无申请记录</text>
            </view>
        </view>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const activeTab = ref('list')
const stipendList = ref([])
const myApplications = ref([])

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

const goApply = (item) => {
    uni.navigateTo({
        url: `/pages/scholarship/apply?type=stipend&id=${item.id}&name=${item.name}&amount=${item.amount}`
    })
}

const loadStipendTypes = async () => {
    try {
        const res = await api.getStipendTypes()
        stipendList.value = res.data || []
    } catch (e) {
        console.error(e)
        stipendList.value = [
            { id: 1, name: '国家助学金', amount: 6000, description: '面向家庭经济困难学生的资助' },
            { id: 2, name: '校级助学金', amount: 3000, description: '学校设立的助学金项目' },
            { id: 3, name: '社会助学金', amount: 2000, description: '社会捐赠的助学金项目' }
        ]
    }
}

const loadMyApplications = async () => {
    try {
        const res = await api.getStipendApplications()
        myApplications.value = res.data || []
    } catch (e) {
        console.error(e)
        myApplications.value = [
            { id: 1, stipend_name: '国家助学金', amount: 6000, status: 'pending', applied_at: '2024-11-01T00:00:00' }
        ]
    }
}

onMounted(() => {
    loadStipendTypes()
    loadMyApplications()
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
    text-align: center;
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
    align-items: center;
    margin-bottom: 16rpx;
}

.card-title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.card-amount {
    font-size: 32rpx;
    font-weight: bold;
    color: #f56c6c;
}

.card-desc {
    font-size: 26rpx;
    color: #999;
    margin-bottom: 20rpx;
    display: block;
}

.card-footer {
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.card-date {
    font-size: 24rpx;
    color: #999;
}

.btn-apply {
    background: #409eff;
    color: #fff;
    padding: 12rpx 30rpx;
    border-radius: 30rpx;
    font-size: 24rpx;
}

.review-section {
    margin-top: 20rpx;
    padding-top: 20rpx;
    border-top: 1rpx solid #f0f0f0;
}

.review-label {
    font-size: 24rpx;
    color: #666;
    display: block;
    margin-bottom: 8rpx;
}

.review-content {
    font-size: 26rpx;
    color: #333;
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

.tag-info {
    background: #f4f4f5;
    color: #909399;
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