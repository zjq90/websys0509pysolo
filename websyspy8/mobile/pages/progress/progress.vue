<template>
  <view class="progress-container">
    <view class="filter-tabs">
      <view 
        class="tab-item" 
        :class="{ active: activeTab === index }"
        v-for="(tab, index) in tabs" 
        :key="index"
        @click="switchTab(index)"
      >
        {{ tab.name }}
      </view>
    </view>

    <scroll-view class="process-list" scroll-y>
      <view 
        class="process-card" 
        v-for="(process, pIndex) in filteredProcesses" 
        :key="pIndex"
        @click="viewProcessDetail(process)"
      >
        <view class="card-header">
          <text class="process-title">{{ process.title }}</text>
          <view class="process-status" :class="process.status">{{ process.status_text }}</view>
        </view>
        
        <view class="progress-info">
          <view class="progress-bar">
            <view class="progress-fill" :style="{ width: process.progress + '%' }"></view>
          </view>
          <text class="progress-text">{{ process.progress }}%</text>
        </view>

        <view class="process-steps">
          <view 
            class="step-item" 
            v-for="(step, sIndex) in process.steps" 
            :key="sIndex"
            :class="{ completed: step.completed, current: step.current }"
          >
            <view class="step-dot"></view>
            <view class="step-info">
              <text class="step-name">{{ step.name }}</text>
              <text class="step-time" v-if="step.time">{{ step.time }}</text>
            </view>
          </view>
        </view>

        <view class="card-footer">
          <text class="start-time">开始时间：{{ process.start_time }}</text>
          <text class="end-time" v-if="process.end_time">完成时间：{{ process.end_time }}</text>
        </view>
      </view>

      <view class="empty-tip" v-if="filteredProcesses.length === 0">
        <text class="empty-icon">📋</text>
        <text class="empty-text">暂无进度信息</text>
      </view>
    </scroll-view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const tabs = ref([
  { name: '全部' },
  { name: '进行中' },
  { name: '已完成' }
])

const activeTab = ref(0)

const processes = ref([
  {
    id: 1,
    title: '论文答辩流程',
    type: 'thesis',
    status: 'processing',
    status_text: '进行中',
    progress: 60,
    start_time: '2024-01-01',
    end_time: null,
    steps: [
      { name: '选题申报', completed: true, current: false, time: '2024-01-05' },
      { name: '开题报告', completed: true, current: false, time: '2024-01-20' },
      { name: '中期检查', completed: true, current: false, time: '2024-02-15' },
      { name: '论文初稿', completed: true, current: false, time: '2024-03-01' },
      { name: '论文修改', completed: false, current: true, time: null },
      { name: '盲审', completed: false, current: false, time: null },
      { name: '答辩', completed: false, current: false, time: null },
      { name: '最终稿提交', completed: false, current: false, time: null }
    ]
  },
  {
    id: 2,
    title: '查重评审流程',
    type: 'review',
    status: 'processing',
    status_text: '进行中',
    progress: 40,
    start_time: '2024-01-10',
    end_time: null,
    steps: [
      { name: '论文提交', completed: true, current: false, time: '2024-01-12' },
      { name: '查重检测', completed: true, current: false, time: '2024-01-18' },
      { name: '导师审核', completed: false, current: true, time: null },
      { name: '学院审核', completed: false, current: false, time: null },
      { name: '评审完成', completed: false, current: false, time: null }
    ]
  },
  {
    id: 3,
    title: '培养计划制定',
    type: 'plan',
    status: 'completed',
    status_text: '已完成',
    progress: 100,
    start_time: '2023-09-01',
    end_time: '2023-10-15',
    steps: [
      { name: '计划提交', completed: true, current: false, time: '2023-09-05' },
      { name: '导师审核', completed: true, current: false, time: '2023-09-20' },
      { name: '学院审核', completed: true, current: false, time: '2023-10-01' },
      { name: '最终确认', completed: true, current: false, time: '2023-10-15' }
    ]
  }
])

const filteredProcesses = computed(() => {
  if (activeTab.value === 0) return processes.value
  if (activeTab.value === 1) return processes.value.filter(p => p.status === 'processing')
  return processes.value.filter(p => p.status === 'completed')
})

const switchTab = (index) => {
  activeTab.value = index
}

const viewProcessDetail = (process) => {
  uni.showToast({
    title: `查看${process.title}详情`,
    icon: 'none'
  })
}
</script>

<style scoped>
.progress-container {
  min-height: 100vh;
  background: #f5f5f5;
}

.filter-tabs {
  display: flex;
  background: #fff;
  padding: 20rpx 30rpx;
  gap: 20rpx;
}

.tab-item {
  flex: 1;
  text-align: center;
  padding: 16rpx 0;
  font-size: 26rpx;
  color: #666;
  background: #f5f5f5;
  border-radius: 40rpx;
}

.tab-item.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.process-list {
  padding: 20rpx 30rpx;
  height: calc(100vh - 140rpx);
}

.process-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24rpx;
}

.process-title {
  font-size: 32rpx;
  font-weight: 500;
  color: #333;
}

.process-status {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
}

.process-status.processing {
  background: #ecf5ff;
  color: #409eff;
}

.process-status.completed {
  background: #f0f9eb;
  color: #67c23a;
}

.progress-info {
  display: flex;
  align-items: center;
  gap: 20rpx;
  margin-bottom: 30rpx;
}

.progress-bar {
  flex: 1;
  height: 12rpx;
  background: #f0f0f0;
  border-radius: 6rpx;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 6rpx;
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 26rpx;
  font-weight: 500;
  color: #667eea;
  min-width: 80rpx;
  text-align: right;
}

.process-steps {
  padding-left: 10rpx;
}

.step-item {
  position: relative;
  display: flex;
  align-items: flex-start;
  gap: 20rpx;
  padding-bottom: 30rpx;
}

.step-item:last-child {
  padding-bottom: 0;
}

.step-item::before {
  content: '';
  position: absolute;
  left: 10rpx;
  top: 30rpx;
  width: 4rpx;
  height: calc(100% - 30rpx);
  background: #e0e0e0;
}

.step-item.completed::before {
  background: #67c23a;
}

.step-item:last-child::before {
  display: none;
}

.step-dot {
  width: 24rpx;
  height: 24rpx;
  border-radius: 50%;
  background: #e0e0e0;
  position: relative;
  z-index: 1;
  flex-shrink: 0;
  margin-top: 6rpx;
}

.step-item.completed .step-dot {
  background: #67c23a;
}

.step-item.current .step-dot {
  background: #667eea;
  box-shadow: 0 0 0 8rpx rgba(102, 126, 234, 0.2);
}

.step-info {
  flex: 1;
}

.step-name {
  display: block;
  font-size: 26rpx;
  color: #999;
  margin-bottom: 6rpx;
}

.step-item.completed .step-name,
.step-item.current .step-name {
  color: #333;
  font-weight: 500;
}

.step-time {
  font-size: 22rpx;
  color: #999;
}

.card-footer {
  margin-top: 20rpx;
  padding-top: 20rpx;
  border-top: 2rpx solid #f5f5f5;
  display: flex;
  justify-content: space-between;
}

.start-time,
.end-time {
  font-size: 22rpx;
  color: #999;
}

.empty-tip {
  text-align: center;
  padding: 120rpx 40rpx;
}

.empty-icon {
  display: block;
  font-size: 100rpx;
  margin-bottom: 30rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}
</style>
