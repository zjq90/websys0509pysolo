<template>
  <view class="container">
    <view class="year-selector">
      <picker :value="yearIndex" :range="years" @change="onYearChange">
        <view class="picker-box">
          <text class="picker-text">{{ years[yearIndex] }}年招生计划</text>
          <text class="picker-arrow">▼</text>
        </view>
      </picker>
    </view>

    <view class="plan-list">
      <view class="plan-card" v-for="plan in plans" :key="plan.id">
        <view class="plan-header">
          <text class="major-name">{{ plan.major }}</text>
          <view class="degree-tag" :class="plan.degree === '硕士' ? 'master' : 'doctor'">
            {{ plan.degree }}
          </view>
        </view>
        
        <view class="plan-info">
          <view class="info-item">
            <text class="info-label">招生人数</text>
            <text class="info-value">{{ plan.quota }}人</text>
          </view>
          <view class="info-item">
            <text class="info-label">招生类型</text>
            <text class="info-value">{{ plan.type }}</text>
          </view>
        </view>

        <view class="plan-subjects">
          <text class="subjects-label">考试科目：</text>
          <text class="subjects-text">{{ plan.subjects }}</text>
        </view>

        <view class="plan-requirements" v-if="plan.requirements">
          <text class="req-label">报考要求：</text>
          <text class="req-text">{{ plan.requirements }}</text>
        </view>

        <view class="plan-footer">
          <text class="publish-time">发布时间：{{ plan.publishTime }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const yearIndex = ref(0)
const years = ['2024', '2023', '2022']

const plans = ref([
  {
    id: 1,
    major: '计算机科学与技术',
    degree: '硕士',
    quota: 30,
    type: '统考+推免',
    subjects: '101政治、201英语一、301数学一、408计算机学科专业基础综合',
    requirements: '本科为计算机相关专业优先，跨专业需加试',
    publishTime: '2023-09-15'
  },
  {
    id: 2,
    major: '软件工程',
    degree: '硕士',
    quota: 25,
    type: '统考+推免',
    subjects: '101政治、201英语一、302数学二、802软件工程基础',
    requirements: '欢迎跨专业报考，无特殊要求',
    publishTime: '2023-09-15'
  },
  {
    id: 3,
    major: '人工智能',
    degree: '博士',
    quota: 10,
    type: '申请考核',
    subjects: '英语笔试、专业笔试、综合面试',
    requirements: '硕士学历，有相关科研经历优先',
    publishTime: '2023-10-20'
  },
  {
    id: 4,
    major: '电子与通信工程',
    degree: '硕士',
    quota: 20,
    type: '统考+推免',
    subjects: '101政治、201英语一、301数学一、803通信原理',
    requirements: '无特殊要求',
    publishTime: '2023-09-15'
  },
  {
    id: 5,
    major: '数学',
    degree: '硕士',
    quota: 15,
    type: '统考+推免',
    subjects: '101政治、201英语一、601数学分析、804高等代数',
    requirements: '本科为数学或统计相关专业',
    publishTime: '2023-09-20'
  }
])

const onYearChange = (e) => {
  yearIndex.value = e.detail.value
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  min-height: 100vh;
}

.year-selector {
  background: white;
  border-radius: 12rpx;
  padding: 20rpx 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.picker-box {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.picker-text {
  font-size: 30rpx;
  font-weight: 500;
  color: #333;
}

.picker-arrow {
  font-size: 24rpx;
  color: #999;
}

.plan-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.plan-card {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.plan-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
  padding-bottom: 20rpx;
  border-bottom: 1rpx solid #f0f0f0;
}

.major-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.degree-tag {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  color: white;
}

.degree-tag.master {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.degree-tag.doctor {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.plan-info {
  display: flex;
  gap: 40rpx;
  margin-bottom: 20rpx;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.info-label {
  font-size: 24rpx;
  color: #999;
}

.info-value {
  font-size: 28rpx;
  color: #333;
  font-weight: 500;
}

.plan-subjects {
  background: #f5f9ff;
  border-radius: 12rpx;
  padding: 20rpx;
  margin-bottom: 16rpx;
}

.subjects-label {
  font-size: 26rpx;
  color: #409EFF;
  font-weight: 500;
}

.subjects-text {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.plan-requirements {
  background: #fff7e6;
  border-radius: 12rpx;
  padding: 20rpx;
  margin-bottom: 20rpx;
}

.req-label {
  font-size: 26rpx;
  color: #e6a23c;
  font-weight: 500;
}

.req-text {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.plan-footer {
  padding-top: 20rpx;
  border-top: 1rpx solid #f0f0f0;
}

.publish-time {
  font-size: 24rpx;
  color: #999;
}
</style>
