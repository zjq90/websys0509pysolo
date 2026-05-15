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

    <view class="check-list">
      <view 
        v-for="item in checkList" 
        :key="item.id" 
        class="check-item card"
      >
        <view class="check-header">
          <text class="check-title">{{ item.thesis_title }}</text>
          <view :class="['status-badge', item.status]">
            {{ statusMap[item.status] }}
          </view>
        </view>
        
        <view class="check-info">
          <view v-if="item.similarity !== null" class="similarity">
            <text class="label">查重率：</text>
            <text :class="['value', getSimilarityClass(item.similarity)]">
              {{ item.similarity }}%
            </text>
          </view>
          <text class="date">📅 {{ item.check_date || '待检测' }}</text>
        </view>

        <view class="check-actions">
          <button v-if="item.status === 'pending'" class="action-btn primary" @click="submitCheck(item.id)">
            提交检测
          </button>
          <button v-if="item.status === 'completed'" class="action-btn success" @click="viewReport(item.id)">
            查看报告
          </button>
          <button class="action-btn outline" @click="uploadFile(item.id)">
            上传文件
          </button>
        </view>
      </view>

      <view v-if="checkList.length === 0" class="empty-state">
        <text class="empty-icon">🔍</text>
        <text class="empty-text">暂无查重记录</text>
      </view>
    </view>

    <view class="fab-btn" @click="createCheck">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script setup>
import { ref } from 'vue'

const currentTab = ref('all')
const tabs = [
  { label: '全部', value: 'all' },
  { label: '待检测', value: 'pending' },
  { label: '检测中', value: 'checking' },
  { label: '已完成', value: 'completed' },
  { label: '未通过', value: 'failed' }
]

const statusMap = {
  pending: '待检测',
  checking: '检测中',
  completed: '已完成',
  failed: '未通过'
}

const checkList = ref([
  {
    id: 1,
    thesis_title: '基于深度学习的自然语言处理研究',
    status: 'completed',
    similarity: 12.5,
    check_date: '2024-01-15'
  },
  {
    id: 2,
    thesis_title: '人工智能在医疗影像诊断中的应用研究',
    status: 'pending',
    similarity: null,
    check_date: null
  },
  {
    id: 3,
    thesis_title: '大数据时代的数据隐私保护技术研究',
    status: 'checking',
    similarity: null,
    check_date: '2024-01-18'
  }
])

const getSimilarityClass = (similarity) => {
  if (similarity < 15) return 'low'
  if (similarity < 30) return 'medium'
  return 'high'
}

const submitCheck = (id) => {
  uni.showToast({ title: '已提交检测', icon: 'success' })
}

const viewReport = (id) => {
  uni.showToast({ title: '查看报告', icon: 'none' })
}

const uploadFile = (id) => {
  uni.chooseFile({
    count: 1,
    success: (res) => {
      uni.showToast({ title: '上传成功', icon: 'success' })
    }
  })
}

const createCheck = () => {
  uni.showToast({ title: '新建查重', icon: 'none' })
}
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

.check-list {
  .check-item {
    margin-bottom: 20rpx;
    
    .check-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      margin-bottom: 20rpx;
      
      .check-title {
        flex: 1;
        font-size: 30rpx;
        font-weight: 500;
        color: #303133;
        line-height: 1.5;
        margin-right: 20rpx;
      }
    }
    
    .check-info {
      margin-bottom: 20rpx;
      
      .similarity {
        margin-bottom: 10rpx;
        
        .label {
          font-size: 26rpx;
          color: #606266;
        }
        
        .value {
          font-size: 28rpx;
          font-weight: 600;
          
          &.low {
            color: #67c23a;
          }
          
          &.medium {
            color: #e6a23c;
          }
          
          &.high {
            color: #f56c6c;
          }
        }
      }
      
      .date {
        font-size: 24rpx;
        color: #909399;
      }
    }
    
    .check-actions {
      display: flex;
      gap: 20rpx;
      
      .action-btn {
        flex: 1;
        height: 64rpx;
        line-height: 64rpx;
        font-size: 24rpx;
        border-radius: 32rpx;
        border: none;
        
        &.primary {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: #fff;
        }
        
        &.success {
          background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
          color: #fff;
        }
        
        &.outline {
          background-color: #f5f7fa;
          color: #606266;
        }
      }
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
