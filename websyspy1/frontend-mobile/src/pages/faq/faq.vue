<template>
  <view class="container">
    <view class="ask-box">
      <input class="ask-input" v-model="question" placeholder="请输入您的问题..." />
      <button class="ask-btn" @click="submitQuestion" :loading="loading">提问</button>
    </view>

    <view class="tab-bar">
      <view class="tab-item" :class="{ active: activeTab === 'my' }" @click="activeTab = 'my'">
        我的提问
      </view>
      <view class="tab-item" :class="{ active: activeTab === 'public' }" @click="activeTab = 'public'">
        常见问题
      </view>
    </view>

    <view class="faq-list">
      <view class="faq-item" v-for="item in currentList" :key="item.id">
        <view class="question-row">
          <text class="question-text">Q：{{ item.question }}</text>
          <text class="question-time">{{ item.time }}</text>
        </view>
        <view class="answer-row" v-if="item.answer">
          <text class="answer-label">A：</text>
          <text class="answer-text">{{ item.answer }}</text>
        </view>
        <view class="pending-row" v-else>
          <text class="pending-text">等待老师回复...</text>
        </view>
      </view>
    </view>

    <view class="empty" v-if="currentList.length === 0">
      <text class="empty-icon">💬</text>
      <text class="empty-text">暂无提问</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const loading = ref(false)
const question = ref('')
const activeTab = ref('my')

const myQuestions = ref([
  {
    id: 1,
    question: '请问今年计算机专业的分数线大概是多少？',
    answer: '根据往年情况，预计分数线在320-340分之间，具体以当年公布为准。',
    time: '2024-03-10'
  },
  {
    id: 2,
    question: '推免生需要提前联系导师吗？',
    answer: '建议提前联系意向导师，了解导师的研究方向和招生计划，有助于提高录取机会。',
    time: '2024-03-12'
  },
  {
    id: 3,
    question: '复试的具体流程是怎样的？',
    answer: null,
    time: '2024-03-15'
  }
])

const publicQuestions = ref([
  {
    id: 101,
    question: '接受跨专业报考吗？',
    answer: '接受跨专业报考，但部分专业可能需要加试相关科目，具体请查看招生简章。',
    time: '2024-03-01'
  },
  {
    id: 102,
    question: '奖学金覆盖比例是多少？',
    answer: '硕士研究生奖学金覆盖率约80%，包括国家奖学金、学业奖学金等多种类型。',
    time: '2024-03-05'
  },
  {
    id: 103,
    question: '可以调剂到其他专业吗？',
    answer: '符合条件的考生可以申请调剂，具体调剂政策请关注后续发布的调剂通知。',
    time: '2024-03-08'
  },
  {
    id: 104,
    question: '研究生学制是几年？',
    answer: '硕士研究生学制一般为2-3年，博士研究生学制一般为3-4年，具体以各学院培养方案为准。',
    time: '2024-02-28'
  }
])

const currentList = computed(() => {
  return activeTab.value === 'my' ? myQuestions.value : publicQuestions.value
})

const submitQuestion = () => {
  if (!question.value.trim()) {
    uni.showToast({ title: '请输入问题', icon: 'none' })
    return
  }
  
  loading.value = true
  setTimeout(() => {
    myQuestions.value.unshift({
      id: Date.now(),
      question: question.value,
      answer: null,
      time: new Date().toISOString().split('T')[0]
    })
    question.value = ''
    loading.value = false
    uni.showToast({ title: '提问成功', icon: 'success' })
  }, 1000)
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  min-height: 100vh;
}

.ask-box {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
  display: flex;
  gap: 20rpx;
}

.ask-input {
  flex: 1;
  min-height: 72rpx;
  background: #f5f5f5;
  border-radius: 36rpx;
  padding: 0 24rpx;
  font-size: 28rpx;
}

.ask-btn {
  width: 140rpx;
  height: 72rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 36rpx;
  font-size: 28rpx;
}

.tab-bar {
  display: flex;
  background: white;
  border-radius: 12rpx;
  margin-bottom: 20rpx;
  overflow: hidden;
}

.tab-item {
  flex: 1;
  text-align: center;
  padding: 24rpx 0;
  font-size: 28rpx;
  color: #666;
  transition: all 0.3s;
}

.tab-item.active {
  color: #409EFF;
  font-weight: 500;
  background: #ecf5ff;
}

.faq-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.faq-item {
  background: white;
  border-radius: 16rpx;
  padding: 30rpx;
  box-shadow: 0 2rpx 12rpx rgba(0,0,0,0.06);
}

.question-row {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 20rpx;
}

.question-text {
  flex: 1;
  font-size: 28rpx;
  color: #333;
  font-weight: 500;
  line-height: 1.5;
  padding-right: 20rpx;
}

.question-time {
  font-size: 22rpx;
  color: #999;
  flex-shrink: 0;
}

.answer-row {
  background: #f5f9ff;
  border-radius: 12rpx;
  padding: 20rpx;
  display: flex;
  gap: 8rpx;
}

.answer-label {
  color: #409EFF;
  font-weight: 500;
  font-size: 26rpx;
}

.answer-text {
  flex: 1;
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.pending-row {
  background: #fff7e6;
  border-radius: 12rpx;
  padding: 20rpx;
  text-align: center;
}

.pending-text {
  font-size: 26rpx;
  color: #e6a23c;
}

.empty {
  text-align: center;
  padding: 120rpx 0;
}

.empty-icon {
  font-size: 100rpx;
  display: block;
  margin-bottom: 20rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}
</style>
