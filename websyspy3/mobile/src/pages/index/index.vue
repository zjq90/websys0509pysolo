<template>
  <view class="index-container">
    <!-- 欢迎区域 -->
    <view class="welcome-section">
      <view class="welcome-bg"></view>
      <view class="welcome-content">
        <text class="welcome-text">欢迎回来</text>
        <text class="user-name">{{ userName }}</text>
        <text class="user-role">{{ getRoleName(userRole) }}</text>
      </view>
    </view>
    
    <!-- 快捷功能 -->
    <view class="quick-section">
      <text class="section-title">快捷功能</text>
      <view class="function-grid">
        <view 
          class="function-item" 
          v-for="item in functionList" 
          :key="item.path"
          @click="navigateTo(item.path)"
        >
          <view class="function-icon" :style="{ background: item.bgColor }">
            {{ item.icon }}
          </view>
          <text class="function-name">{{ item.name }}</text>
        </view>
      </view>
    </view>
    
    <!-- 待办事项 -->
    <view class="todo-section" v-if="todoList.length > 0">
      <text class="section-title">待办事项</text>
      <view class="todo-list">
        <view class="todo-item" v-for="item in todoList" :key="item.id">
          <view class="todo-dot" :class="item.type"></view>
          <view class="todo-content">
            <text class="todo-title">{{ item.title }}</text>
            <text class="todo-desc">{{ item.desc }}</text>
          </view>
          <text class="todo-date">{{ item.date }}</text>
        </view>
      </view>
    </view>
    
    <!-- 统计数据 -->
    <view class="stats-section">
      <text class="section-title">数据概览</text>
      <view class="stats-grid">
        <view class="stat-item" v-for="item in statsList" :key="item.label">
          <text class="stat-value">{{ item.value }}</text>
          <text class="stat-label">{{ item.label }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useStore } from 'vuex'

const store = useStore()

const userRole = computed(() => store.getters.userRole)
const userName = computed(() => store.getters.userName)

const todoList = ref([
  { id: 1, title: '论文开题报告待提交', desc: '请在截止日期前完成', date: '3天内', type: 'warning' },
  { id: 2, title: '高等数学成绩已发布', desc: '点击查看详情', date: '今天', type: 'info' }
])

const statsList = ref([
  { value: '8', label: '已修课程' },
  { value: '24', label: '已获学分' },
  { value: '87.5', label: '平均成绩' },
  { value: '2', label: '待办事项' }
])

const studentFunctions = ref([
  { name: '培养方案', icon: '📋', path: '/pages/student/training-plan', bgColor: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' },
  { name: '个人计划', icon: '📝', path: '/pages/student/personal-plan', bgColor: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' },
  { name: '成绩查询', icon: '📊', path: '/pages/student/grades', bgColor: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' },
  { name: '论文管理', icon: '🎓', path: '/pages/student/thesis', bgColor: 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)' },
  { name: '导师评价', icon: '⭐', path: '/pages/student/evaluation', bgColor: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)' },
  { name: '联合培养', icon: '🤝', path: '/pages/student/training-plan', bgColor: 'linear-gradient(135deg, #a8edea 0%, #fed6e3 100%)' }
])

const adminFunctions = ref([
  { name: '培养方案管理', icon: '📋', path: '/pages/admin/training-programs', bgColor: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)' },
  { name: '成绩管理', icon: '📊', path: '/pages/admin/grades-manage', bgColor: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' },
  { name: '论文审核', icon: '🎓', path: '/pages/admin/thesis-review', bgColor: 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)' },
  { name: '学生管理', icon: '👥', path: '/pages/admin/thesis-review', bgColor: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)' }
])

const functionList = computed(() => {
  if (userRole.value === 'STUDENT') {
    return studentFunctions.value
  }
  return adminFunctions.value
})

const getRoleName = (role) => {
  const roleMap = {
    'ADMIN': '系统管理员',
    'STUDENT': '学生',
    'TEACHER': '导师',
    'DEPARTMENT_ADMIN': '院系管理员'
  }
  return roleMap[role] || '用户'
}

const navigateTo = (path) => {
  uni.navigateTo({ url: path })
}

onMounted(() => {
  if (!store.getters.isLoggedIn) {
    uni.reLaunch({ url: '/pages/login/login' })
  }
})
</script>

<style scoped>
.index-container {
  min-height: 100vh;
  padding-bottom: 40rpx;
}

.welcome-section {
  position: relative;
  padding: 60rpx 40rpx 80rpx;
  color: #fff;
}

.welcome-bg {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 300rpx;
  background: linear-gradient(135deg, #409EFF 0%, #667eea 100%);
  border-radius: 0 0 40rpx 40rpx;
}

.welcome-content {
  position: relative;
  z-index: 1;
}

.welcome-text {
  font-size: 28rpx;
  opacity: 0.9;
  display: block;
}

.user-name {
  font-size: 48rpx;
  font-weight: bold;
  display: block;
  margin: 10rpx 0;
}

.user-role {
  font-size: 26rpx;
  opacity: 0.8;
  background: rgba(255, 255, 255, 0.2);
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  display: block;
  margin-bottom: 30rpx;
}

.quick-section,
.todo-section,
.stats-section {
  padding: 0 30rpx;
  margin-bottom: 40rpx;
}

.function-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 30rpx;
}

.function-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.function-icon {
  width: 100rpx;
  height: 100rpx;
  border-radius: 24rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 44rpx;
  margin-bottom: 16rpx;
}

.function-name {
  font-size: 24rpx;
  color: #333;
}

.todo-list {
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
}

.todo-item {
  display: flex;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #f5f5f5;
}

.todo-item:last-child {
  border-bottom: none;
}

.todo-dot {
  width: 16rpx;
  height: 16rpx;
  border-radius: 50%;
  margin-right: 20rpx;
}

.todo-dot.warning {
  background: #E6A23C;
}

.todo-dot.info {
  background: #409EFF;
}

.todo-dot.success {
  background: #67C23A;
}

.todo-content {
  flex: 1;
}

.todo-title {
  font-size: 28rpx;
  color: #333;
  display: block;
  margin-bottom: 8rpx;
}

.todo-desc {
  font-size: 24rpx;
  color: #999;
}

.todo-date {
  font-size: 22rpx;
  color: #409EFF;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20rpx;
}

.stat-item {
  background: #fff;
  border-radius: 16rpx;
  padding: 40rpx 30rpx;
  text-align: center;
}

.stat-value {
  font-size: 52rpx;
  font-weight: bold;
  color: #409EFF;
  display: block;
  margin-bottom: 10rpx;
}

.stat-label {
  font-size: 26rpx;
  color: #666;
}
</style>
