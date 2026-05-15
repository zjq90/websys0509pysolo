<template>
  <view class="container">
    <view class="header-section">
      <text class="page-title">培养方案管理</text>
      <button class="add-btn" @click="showAdd = true">+ 新增</button>
    </view>
    
    <view class="search-section">
      <input 
        class="search-input" 
        v-model="searchKeyword" 
        placeholder="搜索专业名称"
        @confirm="handleSearch"
      />
    </view>
    
    <view class="filter-section">
      <view 
        class="filter-item" 
        v-for="item in filters" 
        :key="item.value"
        :class="{ active: currentFilter === item.value }"
        @click="currentFilter = item.value"
      >
        {{ item.label }}
      </view>
    </view>
    
    <view class="program-list">
      <view class="program-card" v-for="program in filteredPrograms" :key="program.id">
        <view class="card-header">
          <view class="program-info">
            <text class="program-name">{{ program.name }}</text>
            <text class="program-degree">{{ program.degree }}</text>
          </view>
          <view class="program-status" :class="program.status">
            {{ program.statusText }}
          </view>
        </view>
        
        <view class="card-body">
          <view class="info-item">
            <text class="info-label">学制</text>
            <text class="info-value">{{ program.duration }}年</text>
          </view>
          <view class="info-item">
            <text class="info-label">学分要求</text>
            <text class="info-value">{{ program.credits }}学分</text>
          </view>
          <view class="info-item">
            <text class="info-label">课程数量</text>
            <text class="info-value">{{ program.courseCount }}门</text>
          </view>
          <view class="info-item">
            <text class="info-label">创建时间</text>
            <text class="info-value">{{ program.createTime }}</text>
          </view>
        </view>
        
        <view class="card-footer">
          <button class="action-btn secondary" @click="viewDetail(program)">查看详情</button>
          <button class="action-btn primary" @click="editProgram(program)">编辑</button>
          <button class="action-btn danger" v-if="program.status === 'draft'" @click="deleteProgram(program)">删除</button>
        </view>
      </view>
    </view>
    
    <view class="empty-state" v-if="filteredPrograms.length === 0">
      <text class="empty-icon">📋</text>
      <text class="empty-text">暂无培养方案数据</text>
    </view>
  </view>
</template>

<script setup>
import { ref, computed } from 'vue'

const searchKeyword = ref('')
const currentFilter = ref('all')

const filters = ref([
  { label: '全部', value: 'all' },
  { label: '草稿', value: 'draft' },
  { label: '已发布', value: 'published' },
  { label: '已归档', value: 'archived' }
])

const programs = ref([
  {
    id: 1,
    name: '计算机科学与技术',
    degree: '硕士研究生',
    duration: 3,
    credits: 36,
    courseCount: 12,
    createTime: '2023-09-01',
    status: 'published',
    statusText: '已发布'
  },
  {
    id: 2,
    name: '软件工程',
    degree: '硕士研究生',
    duration: 3,
    credits: 34,
    courseCount: 10,
    createTime: '2023-09-15',
    status: 'published',
    statusText: '已发布'
  },
  {
    id: 3,
    name: '人工智能',
    degree: '硕士研究生',
    duration: 3,
    credits: 38,
    courseCount: 14,
    createTime: '2023-10-01',
    status: 'draft',
    statusText: '草稿'
  },
  {
    id: 4,
    name: '数据科学',
    degree: '博士研究生',
    duration: 4,
    credits: 40,
    courseCount: 8,
    createTime: '2023-06-01',
    status: 'archived',
    statusText: '已归档'
  }
])

const filteredPrograms = computed(() => {
  let result = programs.value
  
  if (currentFilter.value !== 'all') {
    result = result.filter(p => p.status === currentFilter.value)
  }
  
  if (searchKeyword.value) {
    result = result.filter(p => p.name.includes(searchKeyword.value))
  }
  
  return result
})

const handleSearch = () => {
  uni.showToast({
    title: '搜索完成',
    icon: 'success'
  })
}

const viewDetail = (program) => {
  uni.showToast({
    title: `查看 ${program.name}`,
    icon: 'none'
  })
}

const editProgram = (program) => {
  uni.showToast({
    title: `编辑 ${program.name}`,
    icon: 'none'
  })
}

const deleteProgram = (program) => {
  uni.showModal({
    title: '确认删除',
    content: `确定要删除培养方案"${program.name}"吗？`,
    success: (res) => {
      if (res.confirm) {
        const index = programs.value.findIndex(p => p.id === program.id)
        if (index > -1) {
          programs.value.splice(index, 1)
        }
        uni.showToast({
          title: '删除成功',
          icon: 'success'
        })
      }
    }
  })
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.header-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.page-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333;
}

.add-btn {
  background: #409EFF;
  color: #fff;
  border: none;
  border-radius: 12rpx;
  padding: 16rpx 30rpx;
  font-size: 26rpx;
}

.search-section {
  margin-bottom: 20rpx;
}

.search-input {
  width: 100%;
  height: 80rpx;
  padding: 0 30rpx;
  background: #fff;
  border-radius: 12rpx;
  font-size: 26rpx;
  box-sizing: border-box;
}

.filter-section {
  display: flex;
  background: #fff;
  border-radius: 16rpx;
  padding: 10rpx;
  margin-bottom: 20rpx;
}

.filter-item {
  flex: 1;
  text-align: center;
  padding: 16rpx;
  font-size: 24rpx;
  color: #666;
  border-radius: 10rpx;
  transition: all 0.3s;
}

.filter-item.active {
  background: #409EFF;
  color: #fff;
  font-weight: 500;
}

.program-list {
  margin-bottom: 20rpx;
}

.program-card {
  background: #fff;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  overflow: hidden;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.program-info {
  flex: 1;
}

.program-name {
  font-size: 30rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}

.program-degree {
  font-size: 24rpx;
  color: #999;
}

.program-status {
  font-size: 22rpx;
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
}

.program-status.published {
  color: #67C23A;
  background: #f0f9eb;
}

.program-status.draft {
  color: #E6A23C;
  background: #fdf6ec;
}

.program-status.archived {
  color: #999;
  background: #f5f5f5;
}

.card-body {
  padding: 30rpx;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20rpx;
}

.info-item {
  display: flex;
  flex-direction: column;
}

.info-label {
  font-size: 22rpx;
  color: #999;
  margin-bottom: 6rpx;
}

.info-value {
  font-size: 26rpx;
  color: #333;
  font-weight: 500;
}

.card-footer {
  display: flex;
  gap: 16rpx;
  padding: 20rpx 30rpx 30rpx;
}

.action-btn {
  flex: 1;
  height: 64rpx;
  border: none;
  border-radius: 10rpx;
  font-size: 24rpx;
}

.action-btn.primary {
  background: #409EFF;
  color: #fff;
}

.action-btn.secondary {
  background: #f5f5f5;
  color: #666;
}

.action-btn.danger {
  background: #fef0f0;
  color: #F56C6C;
}

.empty-state {
  background: #fff;
  border-radius: 16rpx;
  padding: 100rpx 30rpx;
  text-align: center;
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
