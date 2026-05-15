<template>
  <view class="container">
    <view class="search-box">
      <input class="search-input" v-model="searchKeyword" placeholder="搜索导师姓名或研究方向" />
    </view>

    <view class="tutor-list">
      <view class="tutor-card" v-for="tutor in filteredTutors" :key="tutor.id" @click="viewTutor(tutor)">
        <view class="tutor-avatar">
          <text class="avatar-text">{{ tutor.name.charAt(0) }}</text>
        </view>
        <view class="tutor-info">
          <view class="tutor-header">
            <text class="tutor-name">{{ tutor.name }}</text>
            <text class="tutor-title">{{ tutor.title }}</text>
          </view>
          <text class="tutor-major">{{ tutor.major }}</text>
          <text class="tutor-research">研究方向：{{ tutor.research }}</text>
        </view>
        <view class="tutor-arrow">›</view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const searchKeyword = ref('')

const tutors = ref([
  {
    id: 1,
    name: '张教授',
    title: '教授/博导',
    major: '计算机科学与技术',
    research: '人工智能、机器学习、深度学习',
    achievements: '发表SCI论文50余篇，主持国家级项目8项，获得国家科技进步二等奖。',
    email: 'zhang@example.edu.cn',
    students: 35
  },
  {
    id: 2,
    name: '李教授',
    title: '副教授/硕导',
    major: '软件工程',
    research: '软件工程、分布式系统、云计算',
    achievements: '发表论文30余篇，主持省部级项目5项，企业合作经验丰富。',
    email: 'li@example.edu.cn',
    students: 28
  },
  {
    id: 3,
    name: '王教授',
    title: '教授/博导',
    major: '计算机科学与技术',
    research: '数据挖掘、大数据分析、自然语言处理',
    achievements: '发表顶级会议论文20余篇，主持多项重大科研项目，出版专著3部。',
    email: 'wang@example.edu.cn',
    students: 42
  },
  {
    id: 4,
    name: '赵教授',
    title: '教授/博导',
    major: '软件工程',
    research: '软件架构、服务计算、边缘计算',
    achievements: '在软件工程领域有深厚造诣，担任多个国际期刊编委。',
    email: 'zhao@example.edu.cn',
    students: 30
  }
])

const filteredTutors = computed(() => {
  if (!searchKeyword.value) return tutors.value
  return tutors.value.filter(t => 
    t.name.includes(searchKeyword.value) || 
    t.research.includes(searchKeyword.value)
  )
})

const viewTutor = (tutor) => {
  uni.showModal({
    title: tutor.name,
    content: `职称：${tutor.title}\n专业：${tutor.major}\n研究方向：${tutor.research}\n学术成就：${tutor.achievements}\n邮箱：${tutor.email}`,
    showCancel: false
  })
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  min-height: 100vh;
}

.search-box {
  margin-bottom: 30rpx;
}

.search-input {
  width: 100%;
  height: 80rpx;
  background: white;
  border-radius: 40rpx;
  padding: 0 30rpx;
  font-size: 28rpx;
  box-sizing: border-box;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.tutor-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.tutor-card {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  display: flex;
  align-items: center;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.tutor-avatar {
  width: 100rpx;
  height: 100rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.avatar-text {
  color: white;
  font-size: 40rpx;
  font-weight: bold;
}

.tutor-info {
  flex: 1;
  margin-left: 24rpx;
  margin-right: 20rpx;
}

.tutor-header {
  display: flex;
  align-items: center;
  margin-bottom: 10rpx;
}

.tutor-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-right: 16rpx;
}

.tutor-title {
  font-size: 22rpx;
  color: white;
  background: #409EFF;
  padding: 4rpx 12rpx;
  border-radius: 20rpx;
}

.tutor-major {
  display: block;
  font-size: 26rpx;
  color: #666;
  margin-bottom: 8rpx;
}

.tutor-research {
  display: block;
  font-size: 24rpx;
  color: #999;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.tutor-arrow {
  font-size: 40rpx;
  color: #ccc;
  flex-shrink: 0;
}
</style>
