
<template>
  <view class="container">
    <view class="stats-card">
      <view class="stat-item">
        <text class="stat-value">{{ stats.pending }}</text>
        <text class="stat-label">待审核</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.approved }}</text>
        <text class="stat-label">已通过</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.rejected }}</text>
        <text class="stat-label">已退回</text>
      </view>
    </view>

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
      >
        <view class="thesis-header">
          <text class="thesis-title">{{ thesis.title }}</text>
          <view :class="['status-badge', thesis.status]">
            {{ statusMap[thesis.status] }}
          </view>
        </view>
        
        <view class="thesis-meta">
          <view class="meta-row">
            <text class="meta-label">学生：</text>
            <text class="meta-value">{{ thesis.student_name }}</text>
          </view>
          <view class="meta-row">
            <text class="meta-label">学号：</text>
            <text class="meta-value">{{ thesis.student_no }}</text>
          </view>
          <view class="meta-row">
            <text class="meta-label">提交时间：</text>
            <text class="meta-value">{{ thesis.submit_time }}</text>
          </view>
        </view>

        <view v-if="thesis.review_comment" class="review-comment">
          <text class="comment-label">审核意见：</text>
          <text class="comment-content">{{ thesis.review_comment }}</text>
        </view>

        <view v-if="thesis.status === 'pending'" class="review-actions">
          <button class="action-btn reject" @click="reviewThesis(thesis.id, 'rejected')">
            退回
          </button>
          <button class="action-btn approve" @click="reviewThesis(thesis.id, 'approved')">
            通过
          </button>
        </view>
      </view>

      <view v-if="thesisList.length === 0" class="empty-state">
        <text class="empty-icon">📋</text>
        <text class="empty-text">暂无审核数据</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const currentTab = ref('pending')
const tabs = [
  { label: '待审核', value: 'pending' },
  { label: '已通过', value: 'approved' },
  { label: '已退回', value: 'rejected' }
]

const statusMap = {
  pending: '待审核',
  approved: '已通过',
  rejected: '已退回'
}

const stats = ref({
  pending: 5,
  approved: 28,
  rejected: 2
})

const thesisList = ref([
  {
    id: 1,
    title: '基于深度学习的自然语言处理研究',
    student_name: '张三',
    student_no: '2021001001',
    submit_time: '2024-01-15 10:30',
    status: 'pending',
    review_comment: ''
  },
  {
    id: 2,
    title: '人工智能在医疗影像诊断中的应用研究',
    student_name: '李四',
    student_no: '2021001002',
    submit_time: '2024-01-14 14:20',
    status: 'pending',
    review_comment: ''
  },
  {
    id: 3,
    title: '大数据时代的数据隐私保护技术研究',
    student_name: '王五',
    student_no: '2021001003',
    submit_time: '2024-01-10 09:15',
    status: 'approved',
    review_comment: '论文结构完整，创新点突出，同意通过。'
  },
  {
    id: 4,
    title: '区块链技术在供应链金融中的应用研究',
    student_name: '赵六',
    student_no: '2021001004',
    submit_time: '2024-01-12 16:45',
    status: 'rejected',
    review_comment: '实验数据不足，建议补充后重新提交。'
  }
])

const reviewThesis = (id, status) => {
  if (status === 'approved') {
    uni.showModal({
      title: '审核通过',
      content: '确定要通过这篇论文的审核吗？',
      success: (res) => {
        if (res.confirm) {
          uni.showToast({ title: '审核通过', icon: 'success' })
        }
      }
    })
  } else {
    uni.showModal({
      title: '退回论文',
      content: '请输入退回原因：',
      editable: true,
      placeholderText: '请输入退回原因',
      success: (res) => {
        if (res.confirm) {
          uni.showToast({ title: '已退回', icon: 'success' })
        }
      }
    })
  }
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.stats-card {
  display: flex;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
  
  .stat-item {
    flex: 1;
    text-align: center;
    
    .stat-value {
      font-size: 48rpx;
      font-weight: 700;
      color: #fff;
      display: block;
      margin-bottom: 8rpx;
    }
    
    .stat-label {
      font-size: 24rpx;
      color: rgba(255, 255, 255, 0.8);
    }
  }
}

.filter-tabs {
  display: flex;
  background-color: #fff;
  border-radius: 16rpx;
  padding: 10rpx;
  margin-bottom: 20rpx;
  overflow-x: auto;
  
  .tab-item {
    flex: 1;
    text-align: center;
    padding: 16rpx;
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
      padding: 20rpx;
      background-color: #f5f7fa;
      border-radius: 12rpx;
      margin-bottom: 20rpx;
      
      .meta-row {
        display: flex;
        padding: 8rpx 0;
        
        .meta-label {
          font-size: 26rpx;
          color: #606266;
          width: 120rpx;
        }
        
        .meta-value {
          font-size: 26rpx;
          color: #303133;
          flex: 1;
        }
      }
    }
    
    .review-comment {
      padding: 20rpx;
      background-color: #f0f9ff;
      border-radius: 12rpx;
      margin-bottom: 20rpx;
      
      .comment-label {
        font-size: 26rpx;
        color: #606266;
        display: block;
        margin-bottom: 8rpx;
      }
      
      .comment-content {
        font-size: 26rpx;
        color: #303133;
        line-height: 1.6;
      }
    }
    
    .review-actions {
      display: flex;
      gap: 20rpx;
      
      .action-btn {
        flex: 1;
        height: 72rpx;
        line-height: 72rpx;
        font-size: 28rpx;
        border-radius: 36rpx;
        border: none;
        font-weight: 500;
        
        &.approve {
          background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
          color: #fff;
        }
        
        &.reject {
          background-color: #fef0f0;
          color: #f56c6c;
        }
      }
    }
  }
}
</style>
