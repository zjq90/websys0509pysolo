<template>
  <view class="container">
    <view class="status-card">
      <view class="status-header">
        <text class="status-title">论文进度</text>
        <text class="status-badge" :class="thesis.status">{{ thesis.statusText }}</text>
      </view>
      <view class="progress-section">
        <view class="progress-bar">
          <view class="progress-fill" :style="{ width: thesis.progress + '%' }"></view>
        </view>
        <text class="progress-text">当前进度：{{ thesis.progress }}%</text>
      </view>
      <view class="milestones">
        <view 
          class="milestone-item" 
          v-for="(item, index) in milestones" 
          :key="index"
          :class="{ completed: item.completed, current: item.current }"
        >
          <view class="milestone-dot"></view>
          <view class="milestone-info">
            <text class="milestone-name">{{ item.name }}</text>
            <text class="milestone-date">{{ item.date }}</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="thesis-info">
      <view class="info-row">
        <text class="info-label">论文题目</text>
        <text class="info-value">{{ thesis.title }}</text>
      </view>
      <view class="info-row">
        <text class="info-label">指导教师</text>
        <text class="info-value">{{ thesis.supervisor }}</text>
      </view>
      <view class="info-row">
        <text class="info-label">研究方向</text>
        <text class="info-value">{{ thesis.researchDirection }}</text>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">待办任务</text>
        <text class="task-count">{{ pendingTasks.length }}项待完成</text>
      </view>
      <view class="task-list">
        <view class="task-item" v-for="task in pendingTasks" :key="task.id">
          <view class="task-checkbox" :class="{ checked: task.completed }" @click="task.completed = !task.completed">
            <text v-if="task.completed">✓</text>
          </view>
          <view class="task-content">
            <text class="task-name" :class="{ done: task.completed }">{{ task.name }}</text>
            <text class="task-deadline">截止：{{ task.deadline }}</text>
          </view>
          <text class="task-priority" :class="task.priority">{{ task.priorityText }}</text>
        </view>
      </view>
    </view>
    
    <view class="section">
      <text class="section-title">评审记录</text>
      <view class="review-list">
        <view class="review-item" v-for="review in reviews" :key="review.id">
          <view class="review-header">
            <text class="reviewer">{{ review.reviewer }}</text>
            <text class="review-time">{{ review.time }}</text>
          </view>
          <text class="review-content">{{ review.content }}</text>
          <view class="review-result" :class="review.result">
            {{ review.resultText }}
          </view>
        </view>
      </view>
    </view>
    
    <button class="submit-btn" @click="handleSubmit">提交开题报告</button>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const thesis = ref({
  title: '基于深度学习的图像分割算法研究',
  supervisor: '张教授',
  researchDirection: '计算机视觉与机器学习',
  status: 'proposal',
  statusText: '开题阶段',
  progress: 35
})

const milestones = ref([
  { name: '选题确认', date: '2023-09-15', completed: true },
  { name: '开题报告', date: '2023-11-30', completed: false, current: true },
  { name: '中期检查', date: '2024-04-30', completed: false },
  { name: '论文答辩', date: '2024-10-30', completed: false }
])

const pendingTasks = ref([
  { id: 1, name: '完成文献综述', deadline: '2023-11-20', priority: 'high', priorityText: '紧急', completed: false },
  { id: 2, name: '撰写研究方法', deadline: '2023-11-25', priority: 'medium', priorityText: '重要', completed: false },
  { id: 3, name: '准备开题PPT', deadline: '2023-11-28', priority: 'medium', priorityText: '重要', completed: true }
])

const reviews = ref([
  { 
    id: 1, 
    reviewer: '张教授', 
    time: '2023-11-10 14:30', 
    content: '选题方向明确，文献调研较为充分，建议进一步细化研究方法和技术路线。',
    result: 'pass',
    resultText: '通过'
  }
])

const handleSubmit = () => {
  uni.showModal({
    title: '提示',
    content: '确定提交开题报告吗？',
    success: (res) => {
      if (res.confirm) {
        uni.showToast({
          title: '提交成功',
          icon: 'success'
        })
      }
    }
  })
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
  padding-bottom: 120rpx;
}

.status-card {
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.status-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30rpx;
}

.status-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.status-badge {
  font-size: 24rpx;
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
}

.status-badge.proposal {
  color: #E6A23C;
  background: #fdf6ec;
}

.progress-section {
  margin-bottom: 40rpx;
}

.progress-bar {
  height: 16rpx;
  background: #f5f5f5;
  border-radius: 8rpx;
  overflow: hidden;
  margin-bottom: 16rpx;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #409EFF 0%, #67C23A 100%);
  border-radius: 8rpx;
  transition: width 0.3s;
}

.progress-text {
  font-size: 24rpx;
  color: #666;
  text-align: right;
  display: block;
}

.milestones {
  position: relative;
  padding-left: 30rpx;
}

.milestone-item {
  position: relative;
  padding-bottom: 40rpx;
  padding-left: 40rpx;
  border-left: 2rpx solid #e5e5e5;
}

.milestone-item:last-child {
  border-left: none;
  padding-bottom: 0;
}

.milestone-dot {
  position: absolute;
  left: -10rpx;
  top: 0;
  width: 20rpx;
  height: 20rpx;
  border-radius: 50%;
  background: #e5e5e5;
}

.milestone-item.completed .milestone-dot {
  background: #67C23A;
}

.milestone-item.current .milestone-dot {
  background: #409EFF;
  box-shadow: 0 0 0 8rpx rgba(64, 158, 255, 0.2);
}

.milestone-name {
  font-size: 26rpx;
  color: #333;
  display: block;
  margin-bottom: 6rpx;
  font-weight: 500;
}

.milestone-item.completed .milestone-name {
  color: #67C23A;
}

.milestone-item.current .milestone-name {
  color: #409EFF;
}

.milestone-date {
  font-size: 22rpx;
  color: #999;
}

.thesis-info {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.info-row {
  display: flex;
  padding: 20rpx 0;
  border-bottom: 1rpx solid #f5f5f5;
}

.info-row:last-child {
  border-bottom: none;
  padding-bottom: 0;
}

.info-label {
  width: 160rpx;
  font-size: 26rpx;
  color: #999;
}

.info-value {
  flex: 1;
  font-size: 26rpx;
  color: #333;
}

.section {
  margin-bottom: 30rpx;
}

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.section-title {
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
}

.task-count {
  font-size: 24rpx;
  color: #E6A23C;
}

.task-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.task-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.task-item:last-child {
  border-bottom: none;
}

.task-checkbox {
  width: 40rpx;
  height: 40rpx;
  border: 2rpx solid #ddd;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 20rpx;
  font-size: 24rpx;
  color: #fff;
}

.task-checkbox.checked {
  background: #67C23A;
  border-color: #67C23A;
}

.task-content {
  flex: 1;
}

.task-name {
  font-size: 26rpx;
  color: #333;
  display: block;
  margin-bottom: 6rpx;
}

.task-name.done {
  text-decoration: line-through;
  color: #999;
}

.task-deadline {
  font-size: 22rpx;
  color: #999;
}

.task-priority {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 12rpx;
}

.task-priority.high {
  color: #F56C6C;
  background: #fef0f0;
}

.task-priority.medium {
  color: #E6A23C;
  background: #fdf6ec;
}

.review-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.review-item {
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.review-item:last-child {
  border-bottom: none;
}

.review-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.reviewer {
  font-size: 26rpx;
  font-weight: 500;
  color: #333;
}

.review-time {
  font-size: 22rpx;
  color: #999;
}

.review-content {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
  display: block;
  margin-bottom: 16rpx;
}

.review-result {
  display: inline-block;
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 12rpx;
}

.review-result.pass {
  color: #67C23A;
  background: #f0f9eb;
}

.submit-btn {
  position: fixed;
  bottom: 40rpx;
  left: 20rpx;
  right: 20rpx;
  height: 88rpx;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  color: #fff;
  border: none;
  border-radius: 16rpx;
  font-size: 30rpx;
  font-weight: 500;
}
</style>
