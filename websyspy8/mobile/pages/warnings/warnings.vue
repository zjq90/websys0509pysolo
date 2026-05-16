<template>
  <view class="warnings-container">
    <view class="filter-tabs">
      <view 
        class="tab-item" 
        :class="{ active: activeTab === index }"
        v-for="(tab, index) in tabs" 
        :key="index"
        @click="switchTab(index)"
      >
        {{ tab.name }}
        <view class="tab-count" v-if="tab.count > 0">{{ tab.count }}</view>
      </view>
    </view>

    <scroll-view class="warning-list" scroll-y>
      <view 
        class="warning-card" 
        v-for="(item, index) in filteredWarnings" 
        :key="index"
        @click="viewDetail(item)"
      >
        <view class="card-header">
          <view class="category-tag" :class="item.category">{{ item.category }}</view>
          <view class="time">{{ item.send_time }}</view>
        </view>
        <view class="card-content">
          <text class="title">{{ item.title }}</text>
          <text class="desc">{{ item.content }}</text>
        </view>
        <view class="card-footer">
          <view class="status" :class="{ unread: !item.is_read }">
            {{ item.is_read ? '已读' : '未读' }}
          </view>
          <view class="handle-status" :class="item.handle_status">
            {{ item.handle_status === 'pending' ? '待处理' : item.handle_status === 'processing' ? '处理中' : '已处理' }}
          </view>
        </view>
      </view>

      <view class="empty-tip" v-if="filteredWarnings.length === 0">
        <text class="empty-icon">📭</text>
        <text class="empty-text">暂无预警信息</text>
      </view>
    </scroll-view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const tabs = ref([
  { name: '全部', count: 5 },
  { name: '未读', count: 2 },
  { name: '成绩', count: 2 },
  { name: '进度', count: 2 },
  { name: '论文', count: 1 }
])

const activeTab = ref(0)

const warnings = ref([
  {
    id: 1,
    title: '学业成绩预警',
    content: '您有课程成绩不及格，请及时关注并参加补考',
    category: '成绩',
    send_time: '2024-01-15 10:30',
    is_read: false,
    handle_status: 'pending'
  },
  {
    id: 2,
    title: '学习进度预警',
    content: '您的培养计划进度滞后，请加快进度完成各项要求',
    category: '进度',
    send_time: '2024-01-14 14:20',
    is_read: true,
    handle_status: 'processing'
  },
  {
    id: 3,
    title: '论文进度提醒',
    content: '距离论文答辩还有30天，请抓紧完成论文初稿',
    category: '论文',
    send_time: '2024-01-13 09:00',
    is_read: true,
    handle_status: 'completed'
  },
  {
    id: 4,
    title: '课程成绩提醒',
    content: '高等数学课程成绩已公布，请及时查看',
    category: '成绩',
    send_time: '2024-01-12 16:45',
    is_read: false,
    handle_status: 'pending'
  },
  {
    id: 5,
    title: '培养计划进度提醒',
    content: '请及时更新您的培养计划完成度为60%，请加快进度',
    category: '进度',
    send_time: '2024-01-11 11:30',
    is_read: true,
    handle_status: 'completed'
  }
])

const filteredWarnings = computed(() => {
  if (activeTab.value === 0) return warnings.value
  if (activeTab.value === 1) return warnings.value.filter(w => !w.is_read)
  const categoryMap = { 2: '成绩', 3: '进度', 4: '论文' }
  return warnings.value.filter(w => w.category === categoryMap[activeTab.value])
})

const switchTab = (index) => {
  activeTab.value = index
}

const viewDetail = (item) => {
  uni.showToast({
    title: '查看预警详情',
    icon: 'none'
  })
}
</script>

<style scoped>
.warnings-container {
  min-height: 100vh;
  background: #f5f5f5;
}

.filter-tabs {
  display: flex;
  background: #fff;
  padding: 20rpx 30rpx;
  gap: 20rpx;
  overflow-x: auto;
  white-space: nowrap;
}

.tab-item {
  position: relative;
  padding: 16rpx 32rpx;
  font-size: 26rpx;
  color: #666;
  background: #f5f5f5;
  border-radius: 40rpx;
  display: flex;
  align-items: center;
  gap: 8rpx;
}

.tab-item.active {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.tab-count {
  font-size: 20rpx;
  padding: 2rpx 10rpx;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 20rpx;
}

.warning-list {
  padding: 20rpx 30rpx;
  height: calc(100vh - 180rpx);
}

.warning-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.category-tag {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  color: #fff;
}

.category-tag.成绩 {
  background: linear-gradient(135deg, #f56c6c 0%, #e64340 100%);
}

.category-tag.进度 {
  background: linear-gradient(135deg, #e6a23c 0%, #d4870c 100%);
}

.category-tag.论文 {
  background: linear-gradient(135deg, #409eff 0%, #66b1ff 100%);
}

.time {
  font-size: 22rpx;
  color: #999;
}

.card-content {
  margin-bottom: 20rpx;
}

.title {
  display: block;
  font-size: 30rpx;
  font-weight: 500;
  color: #333;
  margin-bottom: 12rpx;
}

.desc {
  font-size: 24rpx;
  color: #666;
  line-height: 1.6;
}

.card-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 20rpx;
  border-top: 2rpx solid #f5f5f5;
}

.status {
  font-size: 24rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  background: #f0f0f0;
  color: #999;
}

.status.unread {
  background: #fff5f5;
  color: #f56c6c;
}

.handle-status {
  font-size: 24rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
}

.handle-status.pending {
  background: #fff7e6;
  color: #e6a23c;
}

.handle-status.processing {
  background: #ecf5ff;
  color: #409eff;
}

.handle-status.completed {
  background: #f0f9eb;
  color: #67c23a;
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
