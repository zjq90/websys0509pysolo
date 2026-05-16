<template>
    <view class="container">
        <view class="tabs">
            <view :class="['tab', activeTab === 'scholarship' ? 'active' : '']" @click="activeTab = 'scholarship'">
                奖学金
            </view>
            <view :class="['tab', activeTab === 'stipend' ? 'active' : '']" @click="activeTab = 'stipend'">
                助学金
            </view>
        </view>
        
        <view class="list" v-if="activeTab === 'scholarship'">
            <view class="card" v-for="item in scholarshipList" :key="item.id" @click="applyScholarship(item)">
                <view class="card-header">
                    <text class="name">{{ item.name }}</text>
                    <view :class="['tag', item.is_active ? 'tag-success' : 'tag-info']">
                        {{ item.is_active ? '可申请' : '已截止' }}
                    </view>
                </view>
                <view class="amount">
                    <text class="amount-label">金额:</text>
                    <text class="amount-value">¥ {{ item.amount }}</text>
                </view>
                <text class="description">{{ item.description || '暂无描述' }}</text>
                <view class="criteria" v-if="item.criteria">
                    <text class="criteria-label">申请条件: {{ item.criteria }}</text>
                </view>
            </view>
        </view>
        
        <view class="list" v-else>
            <view class="card" v-for="item in stipendList" :key="item.id" @click="applyStipend(item)">
                <view class="card-header">
                    <text class="name">{{ item.name }}</text>
                    <view :class="['tag', item.is_active ? 'tag-success' : 'tag-info']">
                        {{ item.is_active ? '可申请' : '已截止' }}
                    </view>
                </view>
                <view class="amount">
                    <text class="amount-label">金额:</text>
                    <text class="amount-value">¥ {{ item.amount }}</text>
                </view>
                <text class="description">{{ item.description || '暂无描述' }}</text>
            </view>
        </view>
        
        <view class="empty" v-if="(activeTab === 'scholarship' && scholarshipList.length === 0) || (activeTab === 'stipend' && stipendList.length === 0)">
            <text class="empty-icon">📭</text>
            <text class="empty-text">暂无数据</text>
        </view>
        
        <view class="section" style="margin-top: 40rpx;">
            <view class="section-header">
                <text class="section-title">我的申请记录</text>
            </view>
            <view class="card" v-for="app in myApplications" :key="app.id">
                <view class="app-header">
                    <text class="app-name">{{ activeTab === 'scholarship' ? app.scholarship_type?.name : app.stipend_type?.name }}</text>
                    <text :class="['tag', getStatusClass(app.status)]">{{ app.status }}</text>
                </view>
                <text class="app-reason">{{ app.reason || '无申请理由' }}</text>
                <text class="app-date">申请时间: {{ formatDate(app.application_date) }}</text>
                <view class="app-review" v-if="app.status !== '待审核'">
                    <text class="review-label">审核意见: {{ app.review_comment || '无' }}</text>
                </view>
            </view>
        </view>
    </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '@/utils/request.js'

const activeTab = ref('scholarship')
const scholarshipList = ref([])
const stipendList = ref([])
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

const mockScholarships = [
    {
        id: 1,
        name: '国家奖学金',
        amount: 8000,
        is_active: true,
        description: '为激励普通本科高校、高等职业学校和高等专科学校学生勤奋学习、努力进取，在德、智、体、美等方面全面发展，由中央政府出资设立的奖励特别优秀学生的奖学金。',
        criteria: '学习成绩排名在专业前10%，综合素质测评优秀'
    },
    {
        id: 2,
        name: '校级一等奖学金',
        amount: 5000,
        is_active: true,
        description: '学校设立的优秀学生奖学金，用于奖励学习成绩优秀、综合表现突出的学生。',
        criteria: '学习成绩排名在专业前20%'
    },
    {
        id: 3,
        name: '社会捐赠奖学金',
        amount: 3000,
        is_active: false,
        description: '由社会各界捐赠设立的奖学金。'
    }
]

const mockStipends = [
    {
        id: 1,
        name: '国家助学金',
        amount: 6000,
        is_active: true,
        description: '面向家庭经济困难学生的资助项目，帮助其完成学业。'
    },
    {
        id: 2,
        name: '校级助学金',
        amount: 3000,
        is_active: true,
        description: '学校设立的助学金，帮助家庭经济困难的学生解决生活问题。'
    }
]

const mockApplications = [
    {
        id: 1,
        scholarship_type: { name: '国家奖学金' },
        reason: '学习成绩优异，综合表现突出',
        status: '待审核',
        application_date: '2024-11-01T10:00:00'
    }
]

const loadScholarships = async () => {
    try {
        const data = await api.getScholarshipTypes()
        scholarshipList.value = data
    } catch (e) {
        console.error(e)
        scholarshipList.value = mockScholarships
    }
}

const loadStipends = async () => {
    try {
        const data = await api.getStipendTypes()
        stipendList.value = data
    } catch (e) {
        console.error(e)
        stipendList.value = mockStipends
    }
}

const loadMyApplications = async () => {
    try {
        if (activeTab.value === 'scholarship') {
            const data = await api.getScholarshipApplications()
            myApplications.value = data
        } else {
            const data = await api.getStipendApplications()
            myApplications.value = data
        }
    } catch (e) {
        console.error(e)
        myApplications.value = mockApplications
    }
}

const applyScholarship = (item) => {
    if (!item.is_active) {
        uni.showToast({ title: '该奖学金已截止申请', icon: 'none' })
        return
    }
    uni.navigateTo({
        url: `/pages/scholarship/apply?id=${item.id}&name=${item.name}`
    })
}

const applyStipend = (item) => {
    if (!item.is_active) {
        uni.showToast({ title: '该助学金已截止申请', icon: 'none' })
        return
    }
    uni.navigateTo({
        url: `/pages/scholarship/apply?type=stipend&id=${item.id}&name=${item.name}&amount=${item.amount}`
    })
}

onMounted(() => {
    loadScholarships()
    loadStipends()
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
    transition: all 0.3s;
}

.tab.active {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: #fff;
    font-weight: bold;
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

.name {
    font-size: 32rpx;
    font-weight: bold;
    color: #333;
}

.amount {
    display: flex;
    align-items: center;
    margin-bottom: 12rpx;
}

.amount-label {
    font-size: 26rpx;
    color: #666;
    margin-right: 10rpx;
}

.amount-value {
    font-size: 36rpx;
    font-weight: bold;
    color: #f56c6c;
}

.description {
    display: block;
    font-size: 26rpx;
    color: #666;
    line-height: 1.6;
    margin-bottom: 8rpx;
}

.criteria {
    background: #f5f7fa;
    padding: 16rpx;
    border-radius: 12rpx;
    margin-top: 8rpx;
}

.criteria-label {
    font-size: 24rpx;
    color: #999;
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
    margin-bottom: 12rpx;
}

.app-name {
    font-size: 28rpx;
    font-weight: 500;
    color: #333;
}

.app-reason {
    display: block;
    font-size: 26rpx;
    color: #666;
    margin-bottom: 8rpx;
}

.app-date {
    font-size: 24rpx;
    color: #999;
}

.app-review {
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
