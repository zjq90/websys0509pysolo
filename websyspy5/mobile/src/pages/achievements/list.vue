
<template>
  <view class="container">
    <view class="achievement-tabs">
      <view 
        v-for="tab in tabs" 
        :key="tab.value"
        :class="['tab-item', { active: currentTab === tab.value }]"
        @click="currentTab = tab.value"
      >
        <text class="tab-icon">{{ tab.icon }}</text>
        <text class="tab-label">{{ tab.label }}</text>
      </view>
    </view>

    <view class="achievement-list">
      <view 
        v-for="item in achievementList" 
        :key="item.id" 
        class="achievement-item card"
      >
        <view class="achievement-icon">{{ getTypeIcon(item.type) }}</view>
        <view class="achievement-content">
          <text class="achievement-title">{{ item.title }}</text>
          <view class="achievement-meta">
            <text class="meta-item">📅 {{ item.publish_date }}</text>
            <text class="meta-item">{{ getTypeName(item.type) }}</text>
          </view>
          <view v-if="item.authors" class="authors">
            作者：{{ item.authors }}
          </view>
        </view>
        <view class="achievement-status">
          <view :class="['status-badge', item.status]">
            {{ statusMap[item.status] }}
          </view>
        </view>
      </view>

      <view v-if="achievementList.length === 0" class="empty-state">
        <text class="empty-icon">🏆</text>
        <text class="empty-text">暂无科研成果记录</text>
      </view>
    </view>

    <view class="fab-btn" @click="createAchievement">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const currentTab = ref('all')
const tabs = [
  { label: '全部', value: 'all', icon: '📚' },
  { label: '论文', value: 'paper', icon: '📄' },
  { label: '著作', value: 'book', icon: '📕' },
  { label: '专利', value: 'patent', icon: '💡' },
  { label: '获奖', value: 'award', icon: '🏅' },
  { label: '会议', value: 'conference', icon: '🎤' }
]

const statusMap = {
  pending: '待审核',
  approved: '已通过',
  rejected: '已拒绝'
}

const typeMap = {
  paper: '学术论文',
  book: '专著著作',
  patent: '发明专利',
  award: '获奖成果',
  conference: '学术会议'
}

const allAchievements = ref([
  {
    id: 1,
    title: '深度学习在自然语言处理中的应用研究',
    type: 'paper',
    status: 'approved',
    publish_date: '2024-01-10',
    authors: '张三, 李四, 王五'
  },
  {
    id: 2,
    title: '一种基于人工智能的图像识别方法',
    type: 'patent',
    status: 'pending',
    publish_date: '2024-01-15',
    authors: '张三'
  },
  {
    id: 3,
    title: '2024年度优秀研究生奖学金',
    type: 'award',
    status: 'approved',
    publish_date: '2024-01-08',
    authors: ''
  },
  {
    id: 4,
    title: '国际人工智能学术会议报告',
    type: 'conference',
    status: 'approved',
    publish_date: '2023-12-20',
    authors: '张三'
  }
])

const achievementList = computed(() => {
  if (currentTab.value === 'all') {
    return allAchievements.value
  }
  return allAchievements.value.filter(item => item.type === currentTab.value)
})

const getTypeIcon = (type) => {
  const iconMap = {
    paper: '📄',
    book: '📕',
    patent: '💡',
    award: '🏅',
    conference: '🎤'
  }
  return iconMap[type] || '📚'
}

const getTypeName = (type) => {
  return typeMap[type] || '其他'
}

const createAchievement = () => {
  uni.showToast({ title: '添加科研成果', icon: 'none' })
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.achievement-tabs {
  display: flex;
  background-color: #fff;
  border-radius: 16rpx;
  padding: 20rpx 10rpx;
  margin-bottom: 20rpx;
  overflow-x: auto;
  
  .tab-item {
    flex-shrink: 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    padding: 10rpx 24rpx;
    border-radius: 12rpx;
    transition: all 0.3s;
    
    .tab-icon {
      font-size: 36rpx;
      margin-bottom: 8rpx;
    }
    
    .tab-label {
      font-size: 22rpx;
      color: #606266;
    }
    
    &.active {
      background-color: #ecf5ff;
      
      .tab-label {
        color: #409eff;
        font-weight: 500;
      }
    }
  }
}

.achievement-list {
  .achievement-item {
    display: flex;
    align-items: flex-start;
    margin-bottom: 20rpx;
    
    .achievement-icon {
      width: 80rpx;
      height: 80rpx;
      background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
      border-radius: 16rpx;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 36rpx;
      margin-right: 24rpx;
      flex-shrink: 0;
    }
    
    .achievement-content {
      flex: 1;
      
      .achievement-title {
        font-size: 28rpx;
        font-weight: 500;
        color: #303133;
        line-height: 1.5;
        display: block;
        margin-bottom: 12rpx;
      }
      
      .achievement-meta {
        display: flex;
        flex-wrap: wrap;
        gap: 20rpx;
        margin-bottom: 10rpx;
        
        .meta-item {
          font-size: 22rpx;
          color: #909399;
        }
      }
      
      .authors {
        font-size: 24rpx;
        color: #606266;
      }
    }
    
    .achievement-status {
      margin-left: 20rpx;
      flex-shrink: 0;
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
