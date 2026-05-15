<template>
  <view class="container">
    <view class="header-section">
      <text class="page-title">论文审核</text>
      <view class="tab-bar">
        <view 
          class="tab-item" 
          v-for="tab in tabs" 
          :key="tab.value"
          :class="{ active: currentTab === tab.value }"
          @click="currentTab = tab.value"
        >
          {{ tab.label }}
          <text class="tab-count" v-if="tab.count">{{ tab.count }}</text>
        </view>
      </view>
    </view>
    
    <view class="filter-section">
      <picker class="filter-picker" @change="onStageChange" :value="stageIndex" :range="stages">
        <view class="picker-text">{{ stages[stageIndex] }}</view>
      </picker>
      <picker class="filter-picker" @change="onDeptChange" :value="deptIndex" :range="departments">
        <view class="picker-text">{{ departments[deptIndex] }}</view>
      </picker>
    </view>
    
    <view class="review-list">
      <view class="review-card" v-for="item in reviewList" :key="item.id">
        <view class="card-header">
          <view class="thesis-basic">
            <text class="thesis-title">{{ item.title }}</text>
            <view class="thesis-meta">
              <text class="meta-item">学生：{{ item.studentName }}</text>
              <text class="meta-item">导师：{{ item.supervisor }}</text>
            </view>
          </view>
          <view class="review-status" :class="item.status">
            {{ item.statusText }}
          </view>
        </view>
        
        <view class="card-body">
          <view class="info-grid">
            <view class="info-item">
              <text class="info-label">学号</text>
              <text class="info-value">{{ item.studentId }}</text>
            </view>
            <view class="info-item">
              <text class="info-label">专业</text>
              <text class="info-value">{{ item.major }}</text>
            </view>
            <view class="info-item">
              <text class="info-label">审核阶段</text>
              <text class="info-value">{{ item.stage }}</text>
            </view>
            <view class="info-item">
              <text class="info-label">提交时间</text>
              <text class="info-value">{{ item.submitTime }}</text>
            </view>
          </view>
          
          <view class="review-record" v-if="item.lastReview">
            <text class="record-title">上次审核意见</text>
            <view class="record-content">
              <text class="record-reviewer">{{ item.lastReview.reviewer }}</text>
              <text class="record-time">{{ item.lastReview.time }}</text>
            </view>
            <text class="record-text">{{ item.lastReview.content }}</text>
          </view>
        </view>
        
        <view class="card-footer" v-if="item.status === 'pending'">
          <button class="footer-btn reject" @click="handleReject(item)">驳回</button>
          <button class="footer-btn pass" @click="handlePass(item)">通过</button>
        </view>
        <view class="card-footer" v-else>
          <button class="footer-btn view" @click="viewDetail(item)">查看详情</button>
        </view>
      </view>
    </view>
    
    <view class="empty-state" v-if="reviewList.length === 0">
      <text class="empty-icon">🎓</text>
      <text class="empty-text">暂无待审核的论文</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const currentTab = ref('pending')
const stageIndex = ref(0)
const deptIndex = ref(0)

const tabs = ref([
  { label: '待审核', value: 'pending', count: 12 },
  { label: '已通过', value: 'passed', count: 45 },
  { label: '已驳回', value: 'rejected', count: 3 }
])

const stages = ref(['全部阶段', '开题报告', '中期检查', '预答辩', '正式答辩'])
const departments = ref(['全部院系', '计算机学院', '软件学院', '人工智能学院'])

const reviewList = ref([
  {
    id: 1,
    title: '基于深度学习的图像分割算法研究与实现',
    studentName: '张三',
    studentId: '2023001',
    supervisor: '李教授',
    major: '计算机科学与技术',
    stage: '开题报告',
    submitTime: '2023-11-10 14:30',
    status: 'pending',
    statusText: '待审核',
    lastReview: null
  },
  {
    id: 2,
    title: '联邦学习在隐私保护中的应用研究',
    studentName: '李四',
    studentId: '2023002',
    supervisor: '王教授',
    major: '软件工程',
    stage: '中期检查',
    submitTime: '2023-11-08 09:15',
    status: 'pending',
    statusText: '待审核',
    lastReview: null
  },
  {
    id: 3,
    title: '大规模预训练模型的轻量化方法研究',
    studentName: '王五',
    studentId: '2023003',
    supervisor: '张教授',
    major: '人工智能',
    stage: '开题报告',
    submitTime: '2023-11-05 16:45',
    status: 'passed',
    statusText: '已通过',
    lastReview: {
      reviewer: '审核专家A',
      time: '2023-11-06 10:30',
      content: '选题具有较好的研究价值和现实意义，研究方案合理可行，建议通过开题。'
    }
  },
  {
    id: 4,
    title: '图神经网络在推荐系统中的应用',
    studentName: '赵六',
    studentId: '2023004',
    supervisor: '刘教授',
    major: '计算机科学与技术',
    stage: '预答辩',
    submitTime: '2023-10-20 11:00',
    status: 'rejected',
    statusText: '已驳回',
    lastReview: {
      reviewer: '审核专家B',
      time: '2023-10-22 14:00',
      content: '研究内容不够深入，实验设计存在缺陷，建议补充相关实验后重新提交。'
    }
  }
])

const onStageChange = (e) => {
  stageIndex.value = e.detail.value
}

const onDeptChange = (e) => {
  deptIndex.value = e.detail.value
}

const handleReject = (item) => {
  uni.showModal({
    title: '驳回确认',
    content: `确定要驳回"${item.title}"的审核吗？`,
    editable: true,
    placeholderText: '请输入驳回原因',
    success: (res) => {
      if (res.confirm) {
        uni.showToast({
          title: '已驳回',
          icon: 'success'
        })
      }
    }
  })
}

const handlePass = (item) => {
  uni.showModal({
    title: '通过确认',
    content: `确定要通过"${item.title}"的审核吗？`,
    success: (res) => {
      if (res.confirm) {
        uni.showToast({
          title: '审核通过',
          icon: 'success'
        })
      }
    }
  })
}

const viewDetail = (item) => {
  uni.showToast({
    title: `查看 ${item.title} 详情`,
    icon: 'none'
  })
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.header-section {
  margin-bottom: 20rpx;
}

.page-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 20rpx;
}

.tab-bar {
  display: flex;
  background: #fff;
  border-radius: 16rpx;
  padding: 8rpx;
}

.tab-item {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8rpx;
  padding: 20rpx;
  font-size: 26rpx;
  color: #666;
  border-radius: 12rpx;
  transition: all 0.3s;
}

.tab-item.active {
  background: #409EFF;
  color: #fff;
  font-weight: 500;
}

.tab-count {
  background: rgba(0, 0, 0, 0.1);
  padding: 2rpx 12rpx;
  border-radius: 20rpx;
  font-size: 20rpx;
}

.tab-item.active .tab-count {
  background: rgba(255, 255, 255, 0.2);
}

.filter-section {
  display: flex;
  gap: 16rpx;
  margin-bottom: 20rpx;
}

.filter-picker {
  flex: 1;
  background: #fff;
  border-radius: 12rpx;
  height: 80rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.picker-text {
  font-size: 24rpx;
  color: #333;
}

.review-list {
  margin-bottom: 20rpx;
}

.review-card {
  background: #fff;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  overflow: hidden;
}

.card-header {
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.thesis-basic {
  margin-bottom: 16rpx;
}

.thesis-title {
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 12rpx;
  line-height: 1.5;
}

.thesis-meta {
  display: flex;
  gap: 30rpx;
}

.meta-item {
  font-size: 22rpx;
  color: #999;
}

.review-status {
  font-size: 22rpx;
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
  align-self: flex-start;
}

.review-status.pending {
  color: #E6A23C;
  background: #fdf6ec;
}

.review-status.passed {
  color: #67C23A;
  background: #f0f9eb;
}

.review-status.rejected {
  color: #F56C6C;
  background: #fef0f0;
}

.card-body {
  padding: 30rpx;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20rpx;
  margin-bottom: 20rpx;
}

.info-item {
  display: flex;
  flex-direction: column;
}

.info-label {
  font-size: 22rpx;
  color: #999;
  margin-bottom: 6rpx;
}

.info-value {
  font-size: 24rpx;
  color: #333;
  font-weight: 500;
}

.review-record {
  background: #f9f9f9;
  border-radius: 12rpx;
  padding: 20rpx;
}

.record-title {
  font-size: 24rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 12rpx;
}

.record-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12rpx;
}

.record-reviewer {
  font-size: 22rpx;
  color: #409EFF;
  font-weight: 500;
}

.record-time {
  font-size: 20rpx;
  color: #999;
}

.record-text {
  font-size: 24rpx;
  color: #666;
  line-height: 1.6;
}

.card-footer {
  display: flex;
  gap: 16rpx;
  padding: 20rpx 30rpx 30rpx;
  border-top: 1rpx solid #f5f5f5;
}

.footer-btn {
  flex: 1;
  height: 72rpx;
  border: none;
  border-radius: 12rpx;
  font-size: 26rpx;
  font-weight: 500;
}

.footer-btn.reject {
  background: #fef0f0;
  color: #F56C6C;
}

.footer-btn.pass {
  background: #409EFF;
  color: #fff;
}

.footer-btn.view {
  background: #f5f5f5;
  color: #666;
}

.empty-state {
  background: #fff;
  border-radius: 16rpx;
  padding: 100rpx 30rpx;
  text-align: center;
}

.empty-icon {
  font-size: 100rpx;
  display: block;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}
</style>
