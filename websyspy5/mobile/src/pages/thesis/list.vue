<template>
  <view class="container">
    <view class="filter-tabs">
      <view 
        v-for="tab in tabs" 
        :key="tab.value"
        :class="['tab-item', { active: currentTab === tab.value }]"
        @click="currentTab = tab.value"
      >
        {{ tab.label }}
      </view>
    </view>

    <view class="thesis-list">
      <view 
        v-for="thesis in thesisList" 
        :key="thesis.id" 
        class="thesis-item card"
        @click="goToDetail(thesis.id)"
      >
        <view class="thesis-header">
          <text class="thesis-title">{{ thesis.title }}</text>
          <view :class="['status-badge', thesis.status]">
            {{ statusMap[thesis.status] }}
          </view>
        </view>
        <view class="thesis-meta">
          <text class="meta-item">📅 {{ thesis.submission_date || '未提交' }}</text>
        </view>
        <view v-if="thesis.abstract" class="thesis-abstract">
          {{ thesis.abstract.substring(0, 100) }}...
        </view>
      </view>

      <view v-if="thesisList.length === 0" class="empty-state">
        <text class="empty-icon">📝</text>
        <text class="empty-text">暂无论文记录</text>
      </view>
    </view>

    <view class="fab-btn" @click="createThesis">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const currentTab = ref('all')
const tabs = [
  { label: '全部', value: 'all' },
  { label: '草稿', value: 'draft' },
  { label: '审核中', value: 'reviewing' },
  { label: '已通过', value: 'approved' },
  { label: '已退回', value: 'rejected' }
]

const statusMap = {
  draft: '草稿',
  reviewing: '审核中',
  approved: '已通过',
  rejected: '已退回',
  submitted: '已提交'
}

const thesisList = ref([
  {
    id: 1,
    title: '基于深度学习的自然语言处理研究',
    status: 'reviewing',
    submission_date: '2024-01-15',
    abstract: '本文主要研究了深度学习在自然语言处理领域的应用，包括文本分类、情感分析、机器翻译等多个方向...'
  },
  {
    id: 2,
    title: '人工智能在医疗影像诊断中的应用研究',
    status: 'approved',
    submission_date: '2024-01-10',
    abstract: '本研究探讨了人工智能技术在医疗影像诊断中的具体应用方法和效果...'
  },
  {
    id: 3,
    title: '大数据时代的数据隐私保护技术研究',
    status: 'draft',
    submission_date: null,
    abstract: ''
  }
])

const goToDetail = (id) => {
  uni.navigateTo({ url: `/pages/thesis/detail?id=${id}` })
}

const createThesis = () => {
  uni.navigateTo({ url: '/pages/thesis/detail' })
}

onMounted(() => {
  // fetchThesisList()
})
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.filter-tabs {
  display: flex;
  background-color: #fff;
  border-radius: 16rpx;
  padding: 10rpx;
  margin-bottom: 20rpx;
  overflow-x: auto;
  
  .tab-item {
    flex-shrink: 0;
    padding: 16rpx 32rpx;
    font-size: 26rpx;
    color: #606266;
    border-radius: 12rpx;
    transition: all 0.3s;
    
    &.active {
      background-color: #409eff;
      color: #fff;
      font-weight: 500;
    }
  }
}

.thesis-list {
  .thesis-item {
    margin-bottom: 20rpx;
    
    .thesis-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 20rpx;
      
      .thesis-title {
        flex: 1;
        font-size: 30rpx;
        font-weight: 500;
        color: #303133;
        line-height: 1.5;
        margin-right: 20rpx;
      }
    }
    
    .thesis-meta {
      margin-bottom: 16rpx;
      
      .meta-item {
        font-size: 24rpx;
        color: #909399;
      }
    }
    
    .thesis-abstract {
      font-size: 26rpx;
      color: #606266;
      line-height: 1.6;
    }
  }
}

.fab-btn {
  position: fixed;
  right: 40rpx;
  bottom: 200rpx;
  width: 100rpx;
  height: 100rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 20rpx rgba(102, 126, 234, 0.4);
  
  .fab-icon {
    font-size: 48rpx;
    color: #fff;
    font-weight: 300;
  }
}
</style>
