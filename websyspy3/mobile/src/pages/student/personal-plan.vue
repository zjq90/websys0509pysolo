<template>
  <view class="container">
    <view class="plan-header">
      <view class="plan-info">
        <text class="plan-title">个人培养计划</text>
        <text class="plan-status" :class="plan.status">{{ plan.statusText }}</text>
      </view>
      <button class="plan-btn" @click="showEdit = true">编辑计划</button>
    </view>
    
    <view class="stats-card">
      <view class="stat-item" v-for="item in stats" :key="item.label">
        <text class="stat-value">{{ item.value }}</text>
        <text class="stat-label">{{ item.label }}</text>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">已选课程</text>
        <text class="section-count">{{ selectedCourses.length }}门</text>
      </view>
      <view class="course-list">
        <view class="course-item" v-for="course in selectedCourses" :key="course.id">
          <view class="course-main">
            <text class="course-name">{{ course.name }}</text>
            <text class="course-credit">{{ course.credit }}学分</text>
          </view>
          <view class="course-footer">
            <text class="course-term">{{ course.term }}</text>
            <text class="course-status" :class="course.status">{{ course.statusText }}</text>
          </view>
        </view>
      </view>
    </view>
    
    <view class="section">
      <view class="section-header">
        <text class="section-title">可选课程</text>
      </view>
      <view class="course-list">
        <view class="course-item optional" v-for="course in optionalCourses" :key="course.id" @click="selectCourse(course)">
          <view class="course-main">
            <text class="course-name">{{ course.name }}</text>
            <text class="course-credit">{{ course.credit }}学分</text>
          </view>
          <text class="select-btn">+ 选择</text>
        </view>
      </view>
    </view>
    
    <!-- 编辑弹窗 -->
    <uni-popup ref="popup" type="bottom">
      <view class="popup-content" v-if="showEdit">
        <view class="popup-header">
          <text class="popup-title">编辑培养计划</text>
          <text class="popup-close" @click="showEdit = false">×</text>
        </view>
        <view class="popup-body">
          <text class="form-label">研究方向</text>
          <input class="form-input" v-model="editForm.researchDirection" placeholder="请输入研究方向" />
          <text class="form-label">计划说明</text>
          <textarea class="form-textarea" v-model="editForm.description" placeholder="请输入计划说明" />
        </view>
        <view class="popup-footer">
          <button class="submit-btn" @click="savePlan">保存修改</button>
        </view>
      </view>
    </uni-popup>
  </view>
</template>

<script setup>
import { ref, reactive } from 'vue'

const showEdit = ref(false)

const plan = reactive({
  status: 'approved',
  statusText: '已审核'
})

const stats = ref([
  { value: '18', label: '已选学分' },
  { value: '6', label: '已选课程' },
  { value: '36', label: '要求学分' }
])

const selectedCourses = ref([
  { id: 1, name: '高等工程数学', credit: 3, term: '第一学期', status: 'completed', statusText: '已完成' },
  { id: 2, name: '高级算法设计', credit: 3, term: '第一学期', status: 'completed', statusText: '已完成' },
  { id: 3, name: '机器学习', credit: 3, term: '第二学期', status: 'studying', statusText: '学习中' },
  { id: 4, name: '分布式系统', credit: 3, term: '第二学期', status: 'studying', statusText: '学习中' }
])

const optionalCourses = ref([
  { id: 5, name: '计算机视觉', credit: 2, term: '第三学期' },
  { id: 6, name: '自然语言处理', credit: 2, term: '第三学期' },
  { id: 7, name: '数据挖掘', credit: 2, term: '第三学期' }
])

const editForm = reactive({
  researchDirection: '',
  description: ''
})

const selectCourse = (course) => {
  uni.showToast({
    title: `已选择 ${course.name}`,
    icon: 'success'
  })
}

const savePlan = () => {
  uni.showToast({
    title: '保存成功',
    icon: 'success'
  })
  showEdit.value = false
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.plan-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.plan-info {
  flex: 1;
}

.plan-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}

.plan-status {
  font-size: 24rpx;
  padding: 6rpx 16rpx;
  border-radius: 12rpx;
}

.plan-status.approved {
  color: #67C23A;
  background: #f0f9eb;
}

.plan-btn {
  background: #409EFF;
  color: #fff;
  border: none;
  border-radius: 12rpx;
  padding: 16rpx 30rpx;
  font-size: 26rpx;
}

.stats-card {
  display: flex;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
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

.section-count {
  font-size: 24rpx;
  color: #999;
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

.course-item.optional {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.course-main {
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
  font-weight: 500;
}

.course-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.course-term {
  font-size: 22rpx;
  color: #999;
}

.course-status {
  font-size: 22rpx;
  padding: 4rpx 12rpx;
  border-radius: 8rpx;
}

.course-status.completed {
  color: #67C23A;
  background: #f0f9eb;
}

.course-status.studying {
  color: #E6A23C;
  background: #fdf6ec;
}

.select-btn {
  font-size: 24rpx;
  color: #409EFF;
  background: #ecf5ff;
  padding: 10rpx 20rpx;
  border-radius: 12rpx;
}

/* 弹窗样式 */
.popup-content {
  background: #fff;
  border-radius: 24rpx 24rpx 0 0;
  max-height: 80vh;
}

.popup-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.popup-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.popup-close {
  font-size: 48rpx;
  color: #999;
  line-height: 1;
}

.popup-body {
  padding: 30rpx;
}

.form-label {
  font-size: 28rpx;
  color: #333;
  display: block;
  margin-bottom: 16rpx;
  font-weight: 500;
}

.form-input {
  width: 100%;
  height: 80rpx;
  padding: 0 20rpx;
  border: 2rpx solid #e5e5e5;
  border-radius: 12rpx;
  font-size: 28rpx;
  margin-bottom: 30rpx;
  box-sizing: border-box;
}

.form-textarea {
  width: 100%;
  height: 200rpx;
  padding: 20rpx;
  border: 2rpx solid #e5e5e5;
  border-radius: 12rpx;
  font-size: 28rpx;
  box-sizing: border-box;
}

.popup-footer {
  padding: 30rpx;
}

.submit-btn {
  width: 100%;
  height: 88rpx;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  color: #fff;
  border: none;
  border-radius: 16rpx;
  font-size: 30rpx;
  font-weight: 500;
}
</style>
