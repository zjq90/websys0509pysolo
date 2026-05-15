<template>
  <view class="container">
    <view class="summary-card">
      <view class="summary-item">
        <text class="summary-value">{{ summary.totalCredits }}</text>
        <text class="summary-label">已获学分</text>
      </view>
      <view class="summary-item">
        <text class="summary-value">{{ summary.averageScore }}</text>
        <text class="summary-label">平均成绩</text>
      </view>
      <view class="summary-item">
        <text class="summary-value">{{ summary.gpa }}</text>
        <text class="summary-label">GPA</text>
      </view>
    </view>
    
    <view class="filter-section">
      <view 
        class="filter-item" 
        v-for="item in filters" 
        :key="item.value"
        :class="{ active: currentFilter === item.value }"
        @click="currentFilter = item.value"
      >
        {{ item.label }}
      </view>
    </view>
    
    <view class="grades-list">
      <view class="grade-item" v-for="grade in filteredGrades" :key="grade.id">
        <view class="grade-header">
          <text class="course-name">{{ grade.courseName }}</text>
          <text class="grade-score" :class="getScoreClass(grade.score)">{{ grade.score }}</text>
        </view>
        <view class="grade-footer">
          <text class="course-credit">{{ grade.credit }}学分</text>
          <text class="course-term">{{ grade.term }}</text>
          <text class="grade-status" :class="grade.status">{{ grade.statusText }}</text>
        </view>
      </view>
    </view>
    
    <view class="joint-section" v-if="jointCourses.length > 0">
      <view class="section-header">
        <text class="section-title">联合培养课程成绩</text>
        <text class="sync-time">同步于 {{ syncTime }}</text>
      </view>
      <view class="grades-list">
        <view class="grade-item joint" v-for="grade in jointCourses" :key="grade.id">
          <view class="grade-header">
            <text class="course-name">{{ grade.courseName }}</text>
            <text class="grade-score" :class="getScoreClass(grade.score)">{{ grade.score }}</text>
          </view>
          <view class="grade-footer">
            <text class="course-school">{{ grade.school }}</text>
            <text class="course-credit">{{ grade.credit }}学分</text>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const currentFilter = ref('all')

const filters = ref([
  { label: '全部', value: 'all' },
  { label: '必修课', value: 'required' },
  { label: '选修课', value: 'elective' }
])

const summary = ref({
  totalCredits: 24,
  averageScore: 87.5,
  gpa: 3.75
})

const syncTime = ref('2024-01-15 14:30')

const grades = ref([
  { id: 1, courseName: '高等工程数学', score: 92, credit: 3, term: '第一学期', type: 'required', status: 'published', statusText: '已发布' },
  { id: 2, courseName: '高级算法设计', score: 88, credit: 3, term: '第一学期', type: 'required', status: 'published', statusText: '已发布' },
  { id: 3, courseName: '机器学习', score: 85, credit: 3, term: '第二学期', type: 'required', status: 'published', statusText: '已发布' },
  { id: 4, courseName: '分布式系统', score: null, credit: 3, term: '第二学期', type: 'elective', status: 'pending', statusText: '待出分' },
  { id: 5, courseName: '计算机视觉', score: 90, credit: 2, term: '第三学期', type: 'elective', status: 'published', statusText: '已发布' }
])

const jointCourses = ref([
  { id: 6, courseName: '人工智能前沿', score: 86, credit: 2, school: '清华大学深圳研究生院' },
  { id: 7, courseName: '深度学习专题', score: 89, credit: 2, school: '北京大学深圳研究生院' }
])

const filteredGrades = computed(() => {
  if (currentFilter.value === 'all') return grades.value
  return grades.value.filter(g => g.type === currentFilter.value)
})

const getScoreClass = (score) => {
  if (!score) return 'pending'
  if (score >= 90) return 'excellent'
  if (score >= 80) return 'good'
  if (score >= 60) return 'pass'
  return 'fail'
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.summary-card {
  display: flex;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  border-radius: 20rpx;
  padding: 40rpx 30rpx;
  margin-bottom: 20rpx;
}

.summary-item {
  flex: 1;
  text-align: center;
  color: #fff;
}

.summary-value {
  font-size: 44rpx;
  font-weight: bold;
  display: block;
  margin-bottom: 8rpx;
}

.summary-label {
  font-size: 24rpx;
  opacity: 0.9;
}

.filter-section {
  display: flex;
  background: #fff;
  border-radius: 16rpx;
  padding: 10rpx;
  margin-bottom: 20rpx;
}

.filter-item {
  flex: 1;
  text-align: center;
  padding: 20rpx;
  font-size: 26rpx;
  color: #666;
  border-radius: 12rpx;
  transition: all 0.3s;
}

.filter-item.active {
  background: #409EFF;
  color: #fff;
  font-weight: 500;
}

.grades-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
  margin-bottom: 20rpx;
}

.grade-item {
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.grade-item:last-child {
  border-bottom: none;
}

.grade-item.joint {
  background: #fafafa;
}

.grade-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16rpx;
}

.course-name {
  font-size: 28rpx;
  font-weight: 500;
  color: #333;
  flex: 1;
}

.grade-score {
  font-size: 36rpx;
  font-weight: bold;
  min-width: 80rpx;
  text-align: right;
}

.grade-score.excellent {
  color: #67C23A;
}

.grade-score.good {
  color: #409EFF;
}

.grade-score.pass {
  color: #E6A23C;
}

.grade-score.fail {
  color: #F56C6C;
}

.grade-score.pending {
  color: #999;
  font-size: 24rpx;
}

.grade-footer {
  display: flex;
  align-items: center;
  gap: 20rpx;
}

.course-credit,
.course-term,
.course-school {
  font-size: 22rpx;
  color: #999;
}

.grade-status {
  font-size: 22rpx;
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
}

.grade-status.published {
  color: #67C23A;
  background: #f0f9eb;
}

.grade-status.pending {
  color: #999;
  background: #f5f5f5;
}

.joint-section {
  margin-top: 30rpx;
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

.sync-time {
  font-size: 22rpx;
  color: #999;
}
</style>
