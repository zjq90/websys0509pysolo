
<template>
  <view class="container">
    <view class="search-bar">
      <input 
        v-model="searchKeyword" 
        placeholder="搜索学生姓名/学号"
        class="search-input"
      />
      <text class="search-icon">🔍</text>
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

    <view class="student-list">
      <view 
        v-for="student in filteredStudents" 
        :key="student.id" 
        class="student-item card"
      >
        <view class="student-header">
          <view class="student-avatar">{{ student.avatar }}</view>
          <view class="student-info">
            <text class="student-name">{{ student.name }}</text>
            <text class="student-no">学号：{{ student.student_no }}</text>
          </view>
          <view :class="['status-badge', student.status]">
            {{ statusMap[student.status] }}
          </view>
        </view>
        
        <view class="student-detail">
          <view class="detail-row">
            <text class="detail-label">学院：</text>
            <text class="detail-value">{{ student.college }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">专业：</text>
            <text class="detail-value">{{ student.major }}</text>
          </view>
          <view class="detail-row">
            <text class="detail-label">导师：</text>
            <text class="detail-value">{{ student.supervisor }}</text>
          </view>
        </view>

        <view class="student-actions">
          <button class="action-btn" @click="viewDetail(student.id)">查看详情</button>
          <button class="action-btn primary" @click="editStudent(student.id)">编辑</button>
        </view>
      </view>

      <view v-if="filteredStudents.length === 0" class="empty-state">
        <text class="empty-icon">👥</text>
        <text class="empty-text">暂无学生数据</text>
      </view>
    </view>

    <view class="fab-btn" @click="addStudent">
      <text class="fab-icon">+</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const searchKeyword = ref('')
const currentTab = ref('all')
const tabs = [
  { label: '全部', value: 'all' },
  { label: '在读', value: 'studying' },
  { label: '已答辩', value: 'defended' },
  { label: '已毕业', value: 'graduated' }
]

const statusMap = {
  studying: '在读',
  defended: '已答辩',
  graduated: '已毕业'
}

const studentList = ref([
  {
    id: 1,
    name: '张三',
    student_no: '2021001001',
    avatar: '👨‍🎓',
    college: '计算机学院',
    major: '计算机科学与技术',
    supervisor: '李教授',
    status: 'studying'
  },
  {
    id: 2,
    name: '李四',
    student_no: '2021001002',
    avatar: '👩‍🎓',
    college: '计算机学院',
    major: '软件工程',
    supervisor: '王教授',
    status: 'defended'
  },
  {
    id: 3,
    name: '王五',
    student_no: '2021001003',
    avatar: '👨‍🎓',
    college: '人工智能学院',
    major: '智能科学与技术',
    supervisor: '赵教授',
    status: 'graduated'
  }
])

const filteredStudents = computed(() => {
  let list = studentList.value
  
  if (currentTab.value !== 'all') {
    list = list.filter(s => s.status === currentTab.value)
  }
  
  if (searchKeyword.value) {
    list = list.filter(s => 
      s.name.includes(searchKeyword.value) || 
      s.student_no.includes(searchKeyword.value)
    )
  }
  
  return list
})

const viewDetail = (id) => {
  uni.showToast({ title: '查看详情', icon: 'none' })
}

const editStudent = (id) => {
  uni.showToast({ title: '编辑学生信息', icon: 'none' })
}

const addStudent = () => {
  uni.showToast({ title: '添加学生', icon: 'none' })
}
</script>

<style lang="scss" scoped>
.container {
  padding: 20rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.search-bar {
  position: relative;
  margin-bottom: 20rpx;
  
  .search-input {
    width: 100%;
    height: 80rpx;
    padding: 0 60rpx 0 30rpx;
    background-color: #fff;
    border-radius: 40rpx;
    font-size: 28rpx;
    box-sizing: border-box;
  }
  
  .search-icon {
    position: absolute;
    right: 30rpx;
    top: 50%;
    transform: translateY(-50%);
    font-size: 32rpx;
    color: #909399;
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

.student-list {
  .student-item {
    margin-bottom: 20rpx;
    
    .student-header {
      display: flex;
      align-items: center;
      margin-bottom: 20rpx;
      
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
      
      .student-info {
        flex: 1;
        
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
    
    .student-detail {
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
          width: 120rpx;
        }
        
        .detail-value {
          font-size: 26rpx;
          color: #303133;
          flex: 1;
        }
      }
    }
    
    .student-actions {
      display: flex;
      gap: 20rpx;
      
      .action-btn {
        flex: 1;
        height: 64rpx;
        line-height: 64rpx;
        font-size: 24rpx;
        border-radius: 32rpx;
        border: none;
        background-color: #f5f7fa;
        color: #606266;
        
        &.primary {
          background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
          color: #fff;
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
