<template>
  <view class="container">
    <view class="header-card">
      <text class="title">计算机科学与技术</text>
      <text class="subtitle">硕士研究生培养方案</text>
      <view class="info-row">
        <text class="info-item">学制：3年</text>
        <text class="info-item">学分要求：36</text>
      </view>
    </view>
    
    <view class="section">
      <text class="section-title">培养目标</text>
      <view class="content-card">
        <text class="content-text">
          本专业培养具有扎实的计算机科学理论基础和系统的专业知识，
          能够从事计算机科学研究、系统设计与开发的高级专门人才。
        </text>
      </view>
    </view>
    
    <view class="section">
      <text class="section-title">课程设置</text>
      <view class="course-list">
        <view class="course-item" v-for="course in courseList" :key="course.id">
          <view class="course-header">
            <text class="course-name">{{ course.name }}</text>
            <text class="course-credit">{{ course.credit }}学分</text>
          </view>
          <view class="course-info">
            <text class="course-type">{{ course.type }}</text>
            <text class="course-term">{{ course.term }}</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const courseList = ref([
  { id: 1, name: '高等工程数学', credit: 3, type: '必修课', term: '第一学期' },
  { id: 2, name: '高级算法设计', credit: 3, type: '必修课', term: '第一学期' },
  { id: 3, name: '机器学习', credit: 3, type: '必修课', term: '第二学期' },
  { id: 4, name: '分布式系统', credit: 3, type: '选修课', term: '第二学期' },
  { id: 5, name: '计算机视觉', credit: 2, type: '选修课', term: '第三学期' },
  { id: 6, name: '自然语言处理', credit: 2, type: '选修课', term: '第三学期' }
])
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.header-card {
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  border-radius: 20rpx;
  padding: 40rpx;
  color: #fff;
  margin-bottom: 30rpx;
}

.title {
  font-size: 36rpx;
  font-weight: bold;
  display: block;
  margin-bottom: 10rpx;
}

.subtitle {
  font-size: 26rpx;
  opacity: 0.9;
  display: block;
  margin-bottom: 20rpx;
}

.info-row {
  display: flex;
  gap: 40rpx;
}

.info-item {
  font-size: 24rpx;
  background: rgba(255, 255, 255, 0.2);
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
}

.section {
  margin-bottom: 30rpx;
}

.section-title {
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 20rpx;
  padding-left: 10rpx;
}

.content-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}

.content-text {
  font-size: 26rpx;
  color: #666;
  line-height: 1.8;
}

.course-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.course-item {
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.course-item:last-child {
  border-bottom: none;
}

.course-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12rpx;
}

.course-name {
  font-size: 28rpx;
  font-weight: 500;
  color: #333;
}

.course-credit {
  font-size: 24rpx;
  color: #409EFF;
  background: #ecf5ff;
  padding: 6rpx 16rpx;
  border-radius: 12rpx;
}

.course-info {
  display: flex;
  gap: 20rpx;
}

.course-type {
  font-size: 22rpx;
  color: #67C23A;
  background: #f0f9eb;
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
}

.course-term {
  font-size: 22rpx;
  color: #999;
}
</style>
