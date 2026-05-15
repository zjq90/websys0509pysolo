<template>
  <view class="container">
    <view class="teacher-card" v-if="teacherInfo">
      <view class="teacher-avatar">
        <text class="avatar-text">{{ teacherInfo.name.charAt(0) }}</text>
      </view>
      <view class="teacher-info">
        <text class="teacher-name">{{ teacherInfo.name }}</text>
        <text class="teacher-title">{{ teacherInfo.title }}</text>
        <text class="teacher-direction">研究方向：{{ teacherInfo.direction }}</text>
      </view>
    </view>
    
    <view class="section">
      <text class="section-title">导师评价</text>
      <view class="evaluation-list" v-if="evaluations.length > 0">
        <view class="evaluation-item" v-for="item in evaluations" :key="item.id">
          <view class="evaluation-header">
            <text class="evaluation-type">{{ item.type }}</text>
            <text class="evaluation-time">{{ item.time }}</text>
          </view>
          <view class="score-section">
            <text class="score-label">综合评分</text>
            <view class="stars">
              <text class="star" v-for="i in 5" :key="i" :class="{ active: i <= item.score }">★</text>
            </view>
            <text class="score-value">{{ item.score }}.0</text>
          </view>
          <view class="evaluation-content">
            <text class="content-label">评价内容</text>
            <text class="content-text">{{ item.content }}</text>
          </view>
          <view class="evaluation-tags" v-if="item.tags">
            <text class="tag" v-for="tag in item.tags" :key="tag">{{ tag }}</text>
          </view>
        </view>
      </view>
      <view class="empty-state" v-else>
        <text class="empty-icon">📝</text>
        <text class="empty-text">暂无导师评价</text>
      </view>
    </view>
    
    <view class="section">
      <text class="section-title">评价记录统计</text>
      <view class="stats-grid">
        <view class="stat-item">
          <text class="stat-value">{{ stats.total }}</text>
          <text class="stat-label">总评价数</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">{{ stats.averageScore }}</text>
          <text class="stat-label">平均评分</text>
        </view>
        <view class="stat-item">
          <text class="stat-value">{{ stats.thisSemester }}</text>
          <text class="stat-label">本学期</text>
        </view>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">互评活动</text>
        <text class="more-link">查看全部 ›</text>
      </view>
      <view class="activity-list">
        <view class="activity-item" v-for="activity in activities" :key="activity.id">
          <view class="activity-info">
            <text class="activity-name">{{ activity.name }}</text>
            <text class="activity-desc">{{ activity.description }}</text>
            <text class="activity-time">截止时间：{{ activity.deadline }}</text>
          </view>
          <button 
            class="activity-btn" 
            :class="{ done: activity.status === 'done' }"
            @click="handleActivity(activity)"
          >
            {{ activity.status === 'done' ? '已完成' : '去评价' }}
          </button>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const teacherInfo = ref({
  name: '张伟',
  title: '教授、博士生导师',
  direction: '计算机视觉、机器学习'
})

const evaluations = ref([
  {
    id: 1,
    type: '月度评价',
    time: '2023-11-15',
    score: 4,
    content: '本月学习态度认真，能够按时完成各项任务。在文献阅读方面表现突出，但在实验设计方面仍需加强。建议多参与组内讨论，积极与同学交流学习心得。',
    tags: ['学习认真', '文献能力强', '需加强实验']
  },
  {
    id: 2,
    type: '期中评价',
    time: '2023-10-20',
    score: 5,
    content: '学习进度符合预期，研究方向明确，能够独立思考并解决问题。在项目中表现出色，展现了良好的科研潜力。继续保持！',
    tags: ['独立思考', '科研潜力', '表现优秀']
  }
])

const stats = ref({
  total: 8,
  averageScore: '4.6',
  thisSemester: 3
})

const activities = ref([
  {
    id: 1,
    name: '2023年秋季学期师生互评',
    description: '对导师本学期的指导工作进行评价',
    deadline: '2023-12-20',
    status: 'pending'
  },
  {
    id: 2,
    name: '11月月度反馈',
    description: '反馈本月学习情况和遇到的问题',
    deadline: '2023-11-30',
    status: 'done'
  }
])

const handleActivity = (activity) => {
  if (activity.status === 'done') {
    uni.showToast({
      title: '您已完成评价',
      icon: 'none'
    })
  } else {
    uni.showToast({
      title: '跳转到评价页面',
      icon: 'none'
    })
  }
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.teacher-card {
  display: flex;
  align-items: center;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  border-radius: 20rpx;
  padding: 40rpx 30rpx;
  margin-bottom: 20rpx;
}

.teacher-avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: #fff;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 30rpx;
}

.avatar-text {
  font-size: 48rpx;
  font-weight: bold;
  color: #409EFF;
}

.teacher-info {
  flex: 1;
  color: #fff;
}

.teacher-name {
  font-size: 32rpx;
  font-weight: bold;
  display: block;
  margin-bottom: 8rpx;
}

.teacher-title {
  font-size: 24rpx;
  opacity: 0.9;
  display: block;
  margin-bottom: 6rpx;
}

.teacher-direction {
  font-size: 22rpx;
  opacity: 0.8;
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

.more-link {
  font-size: 24rpx;
  color: #409EFF;
}

.evaluation-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.evaluation-item {
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.evaluation-item:last-child {
  border-bottom: none;
}

.evaluation-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.evaluation-type {
  font-size: 26rpx;
  font-weight: 500;
  color: #409EFF;
  background: #ecf5ff;
  padding: 8rpx 20rpx;
  border-radius: 12rpx;
}

.evaluation-time {
  font-size: 22rpx;
  color: #999;
}

.score-section {
  display: flex;
  align-items: center;
  margin-bottom: 20rpx;
}

.score-label {
  font-size: 24rpx;
  color: #666;
  margin-right: 16rpx;
}

.stars {
  flex: 1;
}

.star {
  font-size: 32rpx;
  color: #ddd;
  margin-right: 6rpx;
}

.star.active {
  color: #E6A23C;
}

.score-value {
  font-size: 28rpx;
  font-weight: bold;
  color: #E6A23C;
}

.evaluation-content {
  margin-bottom: 20rpx;
}

.content-label {
  font-size: 24rpx;
  color: #666;
  display: block;
  margin-bottom: 12rpx;
}

.content-text {
  font-size: 26rpx;
  color: #333;
  line-height: 1.8;
}

.evaluation-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 12rpx;
}

.tag {
  font-size: 22rpx;
  color: #67C23A;
  background: #f0f9eb;
  padding: 6rpx 16rpx;
  border-radius: 12rpx;
}

.empty-state {
  background: #fff;
  border-radius: 16rpx;
  padding: 80rpx 30rpx;
  text-align: center;
}

.empty-icon {
  font-size: 80rpx;
  display: block;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 26rpx;
  color: #999;
}

.stats-grid {
  display: flex;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}

.stat-item {
  flex: 1;
  text-align: center;
}

.stat-value {
  font-size: 40rpx;
  font-weight: bold;
  color: #409EFF;
  display: block;
  margin-bottom: 8rpx;
}

.stat-label {
  font-size: 24rpx;
  color: #666;
}

.activity-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.activity-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.activity-item:last-child {
  border-bottom: none;
}

.activity-info {
  flex: 1;
}

.activity-name {
  font-size: 28rpx;
  font-weight: 500;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}

.activity-desc {
  font-size: 24rpx;
  color: #666;
  display: block;
  margin-bottom: 8rpx;
}

.activity-time {
  font-size: 22rpx;
  color: #E6A23C;
}

.activity-btn {
  background: #409EFF;
  color: #fff;
  border: none;
  border-radius: 12rpx;
  padding: 16rpx 30rpx;
  font-size: 24rpx;
}

.activity-btn.done {
  background: #f5f5f5;
  color: #999;
}
</style>
