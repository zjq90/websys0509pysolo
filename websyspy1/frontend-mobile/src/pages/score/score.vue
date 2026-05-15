<template>
  <view class="container">
    <view class="score-card">
      <view class="score-header">
        <text class="score-title">初试成绩</text>
        <text class="score-status">{{ hasScore ? '已发布' : '未发布' }}</text>
      </view>
      
      <view class="score-list" v-if="hasScore">
        <view class="score-item" v-for="item in scores" :key="item.name">
          <text class="subject-name">{{ item.name }}</text>
          <view class="score-right">
            <text class="score-value">{{ item.score }}</text>
            <text class="score-full">/ {{ item.full }}</text>
          </view>
        </view>
        <view class="total-score">
          <text class="total-label">总分</text>
          <text class="total-value">{{ totalScore }}</text>
        </view>
      </view>
      
      <view class="empty-score" v-else>
        <text class="empty-icon">📝</text>
        <text class="empty-text">成绩暂未发布，请耐心等待</text>
      </view>
    </view>

    <view class="score-card" style="margin-top: 30rpx;">
      <view class="score-header">
        <text class="score-title">复试成绩</text>
        <text class="score-status">{{ hasRetestScore ? '已发布' : '未发布' }}</text>
      </view>
      
      <view class="score-list" v-if="hasRetestScore">
        <view class="score-item">
          <text class="subject-name">专业笔试</text>
          <view class="score-right">
            <text class="score-value">85</text>
            <text class="score-full">/ 100</text>
          </view>
        </view>
        <view class="score-item">
          <text class="subject-name">综合面试</text>
          <view class="score-right">
            <text class="score-value">92</text>
            <text class="score-full">/ 100</text>
          </view>
        </view>
        <view class="total-score">
          <text class="total-label">复试总分</text>
          <text class="total-value">177</text>
        </view>
      </view>
      
      <view class="empty-score" v-else>
        <text class="empty-text">复试成绩暂未发布</text>
      </view>
    </view>

    <view class="rank-card">
      <view class="rank-item">
        <text class="rank-label">专业排名</text>
        <text class="rank-value">{{ rank }}</text>
      </view>
      <view class="rank-item">
        <text class="rank-label">招生人数</text>
        <text class="rank-value">{{ total }}</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const hasScore = ref(true)
const hasRetestScore = ref(true)

const scores = ref([
  { name: '思想政治理论', score: 72, full: 100 },
  { name: '英语一', score: 68, full: 100 },
  { name: '数学一', score: 125, full: 150 },
  { name: '计算机学科专业基础综合', score: 132, full: 150 }
])

const rank = ref(8)
const total = ref(30)

const totalScore = computed(() => {
  return scores.value.reduce((sum, item) => sum + item.score, 0)
})
</script>

<style scoped>
.container {
  padding: 20rpx;
  min-height: 100vh;
}

.score-card {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.score-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30rpx;
  padding-bottom: 20rpx;
  border-bottom: 1rpx solid #f0f0f0;
}

.score-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.score-status {
  font-size: 24rpx;
  color: #67C23A;
  background: #f0f9eb;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
}

.score-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.score-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10rpx 0;
}

.subject-name {
  font-size: 28rpx;
  color: #666;
}

.score-right {
  display: flex;
  align-items: baseline;
}

.score-value {
  font-size: 36rpx;
  font-weight: bold;
  color: #409EFF;
  margin-right: 8rpx;
}

.score-full {
  font-size: 24rpx;
  color: #999;
}

.total-score {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 30rpx;
  margin-top: 20rpx;
  border-top: 2rpx solid #f0f0f0;
}

.total-label {
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
}

.total-value {
  font-size: 48rpx;
  font-weight: bold;
  color: #f56c6c;
}

.empty-score {
  text-align: center;
  padding: 60rpx 0;
}

.empty-icon {
  font-size: 80rpx;
  display: block;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}

.rank-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16rpx;
  padding: 40rpx;
  margin-top: 30rpx;
  display: flex;
  justify-content: space-around;
}

.rank-item {
  text-align: center;
}

.rank-label {
  display: block;
  font-size: 26rpx;
  color: rgba(255,255,255,0.8);
  margin-bottom: 12rpx;
}

.rank-value {
  display: block;
  font-size: 48rpx;
  font-weight: bold;
  color: white;
}
</style>
