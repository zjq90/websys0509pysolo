<template>
    <view class="container">
        <view class="tabs">
            <view :class="['tab', activeTab === 'all' ? 'active' : '']" @click="activeTab = 'all'">
                全部岗位
            </view>
            <view :class="['tab', activeTab === 'my' ? 'active' : '']" @click="activeTab = 'my'">
                我的申请
            </view>
        </view>
        
        <view class="position-types">
            <view 
                :class="['type-tag', positionType === '' ? 'active' : '']" 
                @click="positionType = ''"
            >
                全部
            </view>
            <view 
                :class="['type-tag', positionType === '助管' ? 'active' : '']" 
                @click="positionType = '助管'"
            >
                助管
            </view>
            <view 
                :class="['type-tag', positionType === '兼职辅导员' ? 'active' : '']" 
                @click="positionType = '兼职辅导员'"
            >
                辅导员
            </view>
            <view 
                :class="['type-tag', positionType === '助研' ? 'active' : '']" 
                @click="positionType = '助研'"
            >
                助研
            </view>
        </view>
        
        <view class="list" v-if="activeTab === 'all'">
            <view class="card" v-for="item in filteredPositions" :key="item.id" @click="handleApply(item)">
                <view class="card-header">
                    <text class="title">{{ item.title }}</text>
                    <view :class="['tag', item.is_active ? 'tag-success' : 'tag-info']">
                        {{ item.is_active ? '招聘中' : '已结束' }}
                    </view>
                </view>
                <view class="position-type">
                    <text class="type-badge">{{ item.position_type }}</text>
                    <text class="department">{{ item.department }}</text>
                </view>
                <view class="salary">
                    <text class="salary-label">岗位津贴:</text>
                    <text class="salary-value">{{ item.salary ? '¥' + item.salary + '/月' : '面议' }}</text>
                </view>
                <text class="description">{{ item.description || '暂无描述' }}</text>
            </view>
        </view>
        
        <view class="list" v-else>
            <view class="card" v-for="item in myApplications" :key="item.id">
                <view class="card-header">
                    <text class="title">{{ item.position_title }}</text>
                    <text :class="['tag', getStatusClass(item.status)]">{{ item.status }}</text>
                </view>
                <view class="position-type">
                    <text class="type-badge">{{ item.position_type }}</text>
                </view>
                <text class="reason">申请说明: {{ item.resume || '无' }}</text>
                <text class="apply-date">申请时间: {{ formatDate(item.application_date) }}</text>
                <view class="review-section" v-if="item.status !== '待审核'">
                    <text class="review-label">审核意见: {{ item.review_comment || '无' }}</text>
                </view>
            </view>
        </view>
        
        <view class="empty" v-if="(activeTab === 'all' && filteredPositions.length === 0) || (activeTab === 'my' && myApplications.length === 0)">
            <text class="empty-icon">📭</text>
            <text class="empty-text">暂无数据</text>
        </view>
    </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const activeTab = ref('all')
const positionType = ref('')
const positions = ref([])
const myApplications = ref([])

const filteredPositions = computed(() => {
    if (!positionType.value) return positions.value
    return positions.value.filter(p => p.position_type === positionType.value)
})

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

const mockPositions = [
    {
        id: 1,
        title: '教务处学生助理',
        position_type: '助管',
        department: '教务处',
        salary: 1500,
        is_active: true,
        description: '协助教务处老师处理日常行政工作，包括文件整理、数据录入、会议支持等。要求工作认真负责，有较强的沟通能力。'
    },
    {
        id: 2,
        title: '学院兼职辅导员',
        position_type: '兼职辅导员',
        department: '学生工作处',
        salary: 2000,
        is_active: true,
        description: '协助辅导员开展学生思想政治教育、日常管理、心理健康教育等工作。要求有学生工作经验，责任心强。'
    },
    {
        id: 3,
        title: '科研助理',
        position_type: '助研',
        department: '计算机学院',
        salary: 2500,
        is_active: true,
        description: '协助教授进行科研项目研究，包括文献调研、数据分析、实验支持等。要求有相关专业背景，学习能力强。'
    },
    {
        id: 4,
        title: '图书馆学生助理',
        position_type: '助管',
        department: '图书馆',
        salary: 1200,
        is_active: false,
        description: '协助图书馆工作人员进行图书整理、读者服务等工作。'
    }
]

const mockApplications = [
    {
        id: 1,
        position_title: '教务处学生助理',
        position_type: '助管',
        resume: '有丰富的学生工作经验，熟悉办公软件操作，工作认真负责',
        status: '待审核',
        application_date: '2024-11-01T10:00:00'
    }
]

const loadPositions = async () => {
    try {
        const data = await api.getAssistantPositions()
        positions.value = data
    } catch (e) {
        console.error(e)
        positions.value = mockPositions
    }
}

const loadMyApplications = async () => {
    try {
        const data = await api.getAssistantApplications()
        myApplications.value = data.map(item => ({
            ...item,
            position_title: item.position?.title,
            position_type: item.position?.position_type
        }))
    } catch (e) {
        console.error(e)
        myApplications.value = mockApplications
    }
}

const handleApply = (item) => {
    if (!item.is_active) {
        uni.showToast({ title: '该岗位已结束招聘', icon: 'none' })
        return
    }
    uni.navigateTo({
        url: `/pages/assistant/apply?positionId=${item.id}&title=${item.title}&type=${item.position_type}`
    })
}

onMounted(() => {
    loadPositions()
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
    box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.06);
}

.tab {
    flex: 1;
    text-align: center;
    padding: 20rpx;
    border-radius: 12rpx;
    font-size: 28rpx;
    color: #666;
}

.tab.active {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    font-weight: bold;
}

.position-types {
    display: flex;
    flex-wrap: wrap;
    gap: 16rpx;
    margin-bottom: 20rpx;
}

.type-tag {
    padding: 12rpx 24rpx;
    background: #fff;
    border-radius: 30rpx;
    font-size: 24rpx;
    color: #666;
    box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.06);
}

.type-tag.active {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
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

.title {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.position-type {
    display: flex;
    align-items: center;
    gap: 16rpx;
    margin-bottom: 12rpx;
}

.type-badge {
    padding: 8rpx 16rpx;
    background: #e6f7ff;
    color: #1890ff;
    border-radius: 8rpx;
    font-size: 22rpx;
}

.department {
    font-size: 24rpx;
    color: #999;
}

.salary {
    display: flex;
    align-items: center;
    margin-bottom: 12rpx;
}

.salary-label {
    font-size: 26rpx;
    color: #666;
    margin-right: 10rpx;
}

.salary-value {
    font-size: 28rpx;
    font-weight: bold;
    color: #f56c6c;
}

.description {
    display: block;
    font-size: 26rpx;
    color: #666;
    line-height: 1.6;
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
