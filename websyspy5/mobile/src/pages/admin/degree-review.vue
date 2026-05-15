
<template>
  <view class="container">
    <view class="stats-card">
      <view class="stat-item">
        <text class="stat-value">{{ stats.pending }}</text>
        <text class="stat-label">待审核</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.college_approved }}</text>
        <text class="stat-label">学院审核</text>
      </view>
      <view class="stat-item">
        <text class="stat-value">{{ stats.final_approved }}</text>
        <text class="stat-label">已授予</text>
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

    <view class="application-list">
      <view 
        v-for="app in applicationList" 
        :key="app.id" 
        class="application-item card"
      >
        <view class="app-header">
          <view class="student-info">
            <view class="student-avatar">{{ app.avatar }}</view>
            <view class="info-content">
              <text class="student-name">{{ app.student_name }}</text>
              <text class="student-no">{{ app.student_no }} | {{ app.major }}</text>
            </view>
          </view>
          <view :class="['status-badge', app.status]">
            {{ statusMap[app.status] }}
          </view>
        </view>
        
        <view class="app-detail">
          <view class="detail-row">
            <text class="detail-label">申请学位：</text>
            <text class="detail-value">{{ app.degree_name }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">研究方向：</text>
            <text class="detail-value">{{ app.research_direction }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">提交时间：</text>
            <text class="detail-value">{{ app.submit_time }}</text>
          </view>
        </view>

        <view class="progress-section">
          <text class="progress-title">审核进度</text>
          <view class="progress-steps">
            <view 
              v-for="(step, index) in steps" 
              :key="index"
              :class="['step-item', { active: index <= app.current_step, done: index < app.current_step }]"
            >
              <view class="step-dot"></view>
              <text class="step-label">{{ step }}</text>
            </view>
          </view>
        </view>

        <view v-if="app.status === 'pending' || app.status === 'college_approved'" class="review-actions">
          <button class="action-btn reject" @click="reviewApplication(app.id, 'rejected')">
            拒绝
          </button>
          <button class="action-btn approve" @click="reviewApplication(app.id, 'approved')">
            {{ app.status === 'pending' ? '学院审核通过' : '学校审核通过' }}
          </button>
        </view>
      </view>

      <view v-if="applicationList.length === 0" class="empty-state">
        <text class="empty-icon">🎓</text>
        <text class="empty-text">暂无学位申请</text>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const currentTab = ref('pending')
const tabs = [
  { label: '待审核', value: 'pending' },
  { label: '学院审核', value: 'college_approved' },
  { label: '已授予', value: 'final_approved' },
  { label: '已拒绝', value: 'rejected' }
]

const statusMap = {
  pending: '待审核',
  college_approved: '学院审核通过',
  final_approved: '已授予',
  rejected: '已拒绝'
}

const steps = ['提交申请', '学院审核', '学校审核', '学位评定', '授予学位']

const stats = ref({
  pending: 3,
  college_approved: 2,
  final_approved: 25
})

const applicationList = ref([
  {
    id: 1,
    student_name: '张三',
    student_no: '2021001001',
    avatar: '👨‍🎓',
    major: '计算机科学与技术',
    degree_name: '工学硕士',
    research_direction: '深度学习与自然语言处理',
    submit_time: '2024-01-15 10:30',
    status: 'pending',
    current_step: 0
  },
  {
    id: 2,
    student_name: '李四',
    student_no: '2021001002',
    avatar: '👩‍🎓',
    major: '软件工程',
    degree_name: '工学硕士',
    research_direction: '云计算与大数据',
    submit_time: '2024-01-14 14:20',
    status: 'college_approved',
    current_step: 1
  },
  {
    id: 3,
    student_name: '王五',
    student_no: '2021001003',
    avatar: '👨‍🎓',
    major: '智能科学与技术',
    degree_name: '工学硕士',
    research_direction: '计算机视觉',
    submit_time: '2024-01-10 09:15',
    status: 'final_approved',
    current_step: 4
  }
])

const reviewApplication = (id, status) => {
  if (status === 'approved') {
    uni.showModal({
      title: '审核通过',
      content: '确定要通过这个学位申请吗？',
      success: (res) => {
        if (res.confirm) {
          uni.showToast({ title: '审核通过', icon: 'success' })
        }
      }
    })
  } else {
    uni.showModal({
      title: '拒绝申请',
      content: '请输入拒绝原因：',
      editable: true,
      placeholderText: '请输入拒绝原因',
      success: (res) => {
        if (res.confirm) {
          uni.showToast({ title: '已拒绝', icon: 'success' })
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
      font-size: 22rpx;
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
    flex-shrink: 0;
    padding: 16rpx 24rpx;
    font-size: 24rpx;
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

.application-list {
  .application-item {
    margin-bottom: 20rpx;
    
    .app-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 20rpx;
      
      .student-info {
        display: flex;
        align-items: center;
        flex: 1;
        
        .student-avatar {
          width: 80rpx;
          height: 80rpx;
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          border-radius: 50%;
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: 40rpx;
          margin-right: 20rpx;
        }
        
        .info-content {
          .student-name {
            font-size: 30rpx;
            font-weight: 600;
            color: #303133;
            display: block;
            margin-bottom: 8rpx;
          }
          
          .student-no {
            font-size: 24rpx;
            color: #909399;
          }
        }
      }
    }
    
    .app-detail {
      padding: 20rpx;
      background-color: #f5f7fa;
      border-radius: 12rpx;
      margin-bottom: 20rpx;
      
      .detail-row {
        display: flex;
        padding: 8rpx 0;
        
        .detail-label {
          font-size: 26rpx;
          color: #606266;
          width: 140rpx;
        }
        
        .detail-value {
          font-size: 26rpx;
          color: #303133;
          flex: 1;
        }
      }
    }
    
    .progress-section {
      margin-bottom: 20rpx;
      
      .progress-title {
        font-size: 26rpx;
        color: #606266;
        display: block;
        margin-bottom: 16rpx;
      }
      
      .progress-steps {
        display: flex;
        justify-content: space-between;
        
        .step-item {
          display: flex;
          flex-direction: column;
          align-items: center;
          flex: 1;
          position: relative;
          
          &::before {
            content: '';
            position: absolute;
            top: 12rpx;
            left: calc(50% + 16rpx);
            width: calc(100% - 32rpx);
            height: 2rpx;
            background-color: #e4e7ed;
          }
          
          &:last-child::before {
            display: none;
          }
          
          &.active::before {
            background-color: #409eff;
          }
          
          .step-dot {
            width: 24rpx;
            height: 24rpx;
            border-radius: 50%;
            background-color: #e4e7ed;
            margin-bottom: 8rpx;
            z-index: 1;
          }
          
          &.active .step-dot {
            background-color: #409eff;
          }
          
          &.done .step-dot {
            background-color: #67c23a;
          }
          
          .step-label {
            font-size: 18rpx;
            color: #909399;
            text-align: center;
          }
          
          &.active .step-label {
            color: #409eff;
            font-weight: 500;
          }
        }
      }
    }
    
    .review-actions {
      display: flex;
      gap: 20rpx;
      
      .action-btn {
        flex: 1;
        height: 72rpx;
        line-height: 72rpx;
        font-size: 26rpx;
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
