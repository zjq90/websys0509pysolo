<template>
  <view class="container">
    <view class="notice-list">
      <view class="notice-item" v-for="item in notices" :key="item.id" @click="viewDetail(item)">
        <view class="notice-header">
          <text class="notice-title">{{ item.title }}</text>
          <view class="notice-tag" :class="'tag-' + item.type">{{ getTypeName(item.type) }}</view>
        </view>
        <view class="notice-content">{{ item.content }}</view>
        <view class="notice-footer">
          <text class="notice-time">{{ item.time }}</text>
          <text class="notice-views">浏览 {{ item.views }} 次</text>
        </view>
      </view>
    </view>

    <view class="empty" v-if="notices.length === 0">
      <text class="empty-icon">📭</text>
      <text class="empty-text">暂无通知</text>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const notices = ref([
  {
    id: 1,
    title: '2024年硕士研究生招生简章',
    content: '欢迎报考我校2024年硕士研究生！报名时间为2023年10月5日至10月25日，考试时间为2023年12月23日至24日。请各位考生提前做好准备...',
    type: 'admission',
    time: '2024-01-10',
    views: 1256
  },
  {
    id: 2,
    title: '初试成绩查询通知',
    content: '2024年硕士研究生招生考试初试成绩将于2月26日正式公布，考生可登录本系统或学校研究生院官网查询个人成绩...',
    type: 'exam',
    time: '2024-02-20',
    views: 2341
  },
  {
    id: 3,
    title: '复试安排通知',
    content: '复试时间定于3月20日-3月25日，各学院具体安排将于3月15日前公布。请进入复试的考生提前准备好相关材料...',
    type: 'exam',
    time: '2024-03-15',
    views: 892
  },
  {
    id: 4,
    title: '调剂信息公告',
    content: '我校部分专业尚有调剂名额，欢迎符合条件的考生申请调剂。调剂系统将于4月1日开放，具体调剂专业及要求详见附件...',
    type: 'admission',
    time: '2024-03-28',
    views: 1567
  }
])

const getTypeName = (type) => {
  const types = { admission: '招生', exam: '考试', other: '其他' }
  return types[type] || '其他'
}

const viewDetail = (item) => {
  uni.showModal({
    title: item.title,
    content: item.content,
    showCancel: false
  })
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  min-height: 100vh;
}

.notice-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.notice-item {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.notice-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20rpx;
}

.notice-title {
  flex: 1;
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
  line-height: 1.4;
  padding-right: 20rpx;
}

.notice-tag {
  font-size: 22rpx;
  padding: 6rpx 16rpx;
  border-radius: 20rpx;
  color: white;
  flex-shrink: 0;
}

.tag-admission {
  background: #67C23A;
}

.tag-exam {
  background: #E6A23C;
}

.tag-other {
  background: #909399;
}

.notice-content {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
  margin-bottom: 20rpx;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.notice-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 20rpx;
  border-top: 1rpx solid #f0f0f0;
}

.notice-time, .notice-views {
  font-size: 24rpx;
  color: #999;
}

.empty {
  text-align: center;
  padding: 200rpx 0;
}

.empty-icon {
  font-size: 120rpx;
  display: block;
  margin-bottom: 30rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}
</style>
