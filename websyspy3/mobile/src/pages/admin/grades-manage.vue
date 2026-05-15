<template>
  <view class="container">
    <view class="header-section">
      <text class="page-title">成绩管理</text>
      <view class="header-actions">
        <button class="action-btn" @click="handleImport">导入</button>
        <button class="action-btn primary" @click="handlePublish">发布</button>
      </view>
    </view>
    
    <view class="stats-row">
      <view class="stat-card">
        <text class="stat-value">{{ stats.total }}</text>
        <text class="stat-label">总记录数</text>
      </view>
      <view class="stat-card">
        <text class="stat-value">{{ stats.published }}</text>
        <text class="stat-label">已发布</text>
      </view>
      <view class="stat-card">
        <text class="stat-value">{{ stats.pending }}</text>
        <text class="stat-label">待发布</text>
      </view>
    </view>
    
    <view class="filter-section">
      <picker class="filter-picker" @change="onSemesterChange" :value="semesterIndex" :range="semesters">
        <view class="picker-text">{{ semesters[semesterIndex] }}</view>
      </picker>
      <picker class="filter-picker" @change="onCourseChange" :value="courseIndex" :range="courses">
        <view class="picker-text">{{ courses[courseIndex] }}</view>
      </picker>
    </view>
    
    <view class="grade-list">
      <view class="grade-item" v-for="grade in gradeList" :key="grade.id">
        <view class="grade-header">
          <view class="student-info">
            <text class="student-name">{{ grade.studentName }}</text>
            <text class="student-id">{{ grade.studentId }}</text>
          </view>
          <view class="grade-score" :class="getScoreClass(grade.score)">
            {{ grade.score || '-' }}
          </view>
        </view>
        
        <view class="grade-body">
          <view class="info-row">
            <text class="info-label">课程名称</text>
            <text class="info-value">{{ grade.courseName }}</text>
          </view>
          <view class="info-row">
            <text class="info-label">学分</text>
            <text class="info-value">{{ grade.credit }}学分</text>
          </view>
          <view class="info-row">
            <text class="info-label">学期</text>
            <text class="info-value">{{ grade.semester }}</text>
          </view>
          <view class="info-row">
            <text class="info-label">状态</text>
            <text class="info-value status" :class="grade.status">{{ grade.statusText }}</text>
          </view>
        </view>
        
        <view class="grade-footer">
          <button class="footer-btn" @click="viewDetail(grade)">查看</button>
          <button class="footer-btn primary" @click="editGrade(grade)">编辑成绩</button>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const semesterIndex = ref(0)
const courseIndex = ref(0)

const semesters = ref(['2023-2024秋季学期', '2023-2024春季学期', '2024-2025秋季学期'])
const courses = ref(['全部课程', '高等工程数学', '高级算法设计', '机器学习', '分布式系统'])

const stats = ref({
  total: 156,
  published: 120,
  pending: 36
})

const gradeList = ref([
  {
    id: 1,
    studentName: '张三',
    studentId: '2023001',
    courseName: '高等工程数学',
    credit: 3,
    semester: '2023-2024秋季学期',
    score: 92,
    status: 'published',
    statusText: '已发布'
  },
  {
    id: 2,
    studentName: '李四',
    studentId: '2023002',
    courseName: '高等工程数学',
    credit: 3,
    semester: '2023-2024秋季学期',
    score: 88,
    status: 'published',
    statusText: '已发布'
  },
  {
    id: 3,
    studentName: '王五',
    studentId: '2023003',
    courseName: '机器学习',
    credit: 3,
    semester: '2023-2024秋季学期',
    score: null,
    status: 'pending',
    statusText: '待录入'
  },
  {
    id: 4,
    studentName: '赵六',
    studentId: '2023004',
    courseName: '高级算法设计',
    credit: 3,
    semester: '2023-2024秋季学期',
    score: 85,
    status: 'pending',
    statusText: '待发布'
  },
  {
    id: 5,
    studentName: '钱七',
    studentId: '2023005',
    courseName: '分布式系统',
    credit: 3,
    semester: '2023-2024春季学期',
    score: 78,
    status: 'published',
    statusText: '已发布'
  }
])

const onSemesterChange = (e) => {
  semesterIndex.value = e.detail.value
}

const onCourseChange = (e) => {
  courseIndex.value = e.detail.value
}

const getScoreClass = (score) => {
  if (!score) return 'pending'
  if (score >= 90) return 'excellent'
  if (score >= 80) return 'good'
  if (score >= 60) return 'pass'
  return 'fail'
}

const handleImport = () => {
  uni.showActionSheet({
    itemList: ['从Excel导入', '从联合培养系统同步'],
    success: (res) => {
      if (res.tapIndex === 0) {
        uni.showToast({
          title: '请选择Excel文件',
          icon: 'none'
        })
      } else {
        uni.showToast({
          title: '正在同步数据...',
          icon: 'loading'
        })
      }
    }
  })
}

const handlePublish = () => {
  uni.showModal({
    title: '确认发布',
    content: `确定要发布当前筛选的${stats.value.pending}条成绩记录吗？`,
    success: (res) => {
      if (res.confirm) {
        uni.showToast({
          title: '发布成功',
          icon: 'success'
        })
      }
    }
  })
}

const viewDetail = (grade) => {
  uni.showToast({
    title: `查看 ${grade.studentName} 的成绩详情`,
    icon: 'none'
  })
}

const editGrade = (grade) => {
  uni.showToast({
    title: `编辑 ${grade.studentName} 的成绩`,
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
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.page-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
}

.header-actions {
  display: flex;
  gap: 16rpx;
}

.action-btn {
  background: #f5f5f5;
  color: #666;
  border: none;
  border-radius: 10rpx;
  padding: 14rpx 24rpx;
  font-size: 24rpx;
}

.action-btn.primary {
  background: #409EFF;
  color: #fff;
}

.stats-row {
  display: flex;
  gap: 16rpx;
  margin-bottom: 20rpx;
}

.stat-card {
  flex: 1;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx 20rpx;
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
  font-size: 22rpx;
  color: #999;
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

.grade-list {
  margin-bottom: 20rpx;
}

.grade-item {
  background: #fff;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  overflow: hidden;
}

.grade-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.student-info {
  flex: 1;
}

.student-name {
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 6rpx;
}

.student-id {
  font-size: 22rpx;
  color: #999;
}

.grade-score {
  font-size: 44rpx;
  font-weight: bold;
  min-width: 80rpx;
  text-align: center;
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
  color: #ccc;
  font-size: 32rpx;
}

.grade-body {
  padding: 20rpx 30rpx;
}

.info-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12rpx 0;
}

.info-label {
  font-size: 24rpx;
  color: #999;
}

.info-value {
  font-size: 24rpx;
  color: #333;
}

.info-value.status.published {
  color: #67C23A;
}

.info-value.status.pending {
  color: #E6A23C;
}

.grade-footer {
  display: flex;
  gap: 16rpx;
  padding: 20rpx 30rpx 30rpx;
  border-top: 1rpx solid #f5f5f5;
}

.footer-btn {
  flex: 1;
  height: 64rpx;
  background: #f5f5f5;
  color: #666;
  border: none;
  border-radius: 10rpx;
  font-size: 24rpx;
}

.footer-btn.primary {
  background: #409EFF;
  color: #fff;
}
</style>
