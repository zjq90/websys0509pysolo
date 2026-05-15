<template>
  <view class="container">
    <view class="header">
      <view class="welcome">
        <text class="greeting">你好，{{ userInfo?.username || '同学' }} 👋</text>
        <text class="date">{{ currentDate }}</text>
      </view>
    </view>

    <view v-if="isStudent" class="student-stats">
      <view class="stat-card">
        <view class="stat-value">{{ stats.thesisCount || 0 }}</view>
        <view class="stat-label">论文数</view>
      </view>
      <view class="stat-card" style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);">
        <view class="stat-value">{{ stats.achievementCount || 0 }}</view>
        <view class="stat-label">科研成果</view>
      </view>
    </view>

    <view v-if="isAdmin || isCollegeAdmin" class="admin-stats">
      <view class="stat-card">
        <view class="stat-value">{{ stats.totalStudents || 0 }}</view>
        <view class="stat-label">学生总数</view>
      </view>
      <view class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
        <view class="stat-value">{{ stats.pendingReview || 0 }}</view>
        <view class="stat-label">待审核</view>
      </view>
    </view>

    <view class="section-title">快捷功能</view>
    <view class="grid-menu">
      <view class="menu-item" @click="goToPage('/pages/thesis/list')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);">📝</view>
        <text class="menu-text">论文管理</text>
      </view>
      <view class="menu-item" @click="goToPage('/pages/plagiarism/list')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);">🔍</view>
        <text class="menu-text">查重管理</text>
      </view>
      <view class="menu-item" @click="goToPage('/pages/achievements/list')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">🏆</view>
        <text class="menu-text">科研成果</text>
      </view>
      <view class="menu-item" @click="goToPage('/pages/degree/apply')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">🎓</view>
        <text class="menu-text">学位申请</text>
      </view>
    </view>

    <view v-if="isAdmin || isCollegeAdmin" class="section-title">管理功能</view>
    <view v-if="isAdmin || isCollegeAdmin" class="grid-menu">
      <view class="menu-item" @click="goToPage('/pages/admin/students')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);">👥</view>
        <text class="menu-text">学生管理</text>
      </view>
      <view class="menu-item" @click="goToPage('/pages/admin/thesis-review')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);">📋</view>
        <text class="menu-text">论文审核</text>
      </view>
      <view class="menu-item" @click="goToPage('/pages/admin/degree-review')">
        <view class="menu-icon" style="background: linear-gradient(135deg, #d299c2 0%, #fef9d7 100%);">✅</view>
        <text class="menu-text">学位审核</text>
      </view>
    </view>

    <view class="section-title">最近动态</view>
    <view class="card">
      <view v-if="recentActivities.length === 0" class="empty-state">
        <text class="empty-icon">📄</text>
        <text class="empty-text">暂无最近动态</text>
      </view>
      <view v-for="(item, index) in recentActivities" :key="index" class="activity-item">
        <view class="activity-icon">{{ item.icon }}</view>
        <view class="activity-content">
          <text class="activity-title">{{ item.title }}</text>
          <text class="activity-time">{{ item.time }}</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useUserStore } from '../../stores/user'

const userStore = useUserStore()
const userInfo = computed(() => userStore.userInfo)
const isAdmin = computed(() => userStore.isAdmin)
const isCollegeAdmin = computed(() => userStore.isCollegeAdmin)
const isStudent = computed(() => userStore.isStudent)

const currentDate = ref('')
const stats = ref({
  thesisCount: 2,
  achievementCount: 3,
  totalStudents: 156,
  pendingReview: 12
})

const recentActivities = ref([
  { icon: '📝', title: '您提交的论文已通过审核', time: '2小时前' },
  { icon: '🏆', title: '新增一项科研成果记录', time: '1天前' },
  { icon: '🔍', title: '论文查重报告已生成', time: '3天前' }
])

const updateDate = () => {
  const now = new Date()
  const weekDays = ['日', '一', '二', '三', '四', '五', '六']
  currentDate.value = `${now.getFullYear()}年${now.getMonth() + 1}月${now.getDate()}日 星期${weekDays[now.getDay()]}`
}

const goToPage = (url) => {
  uni.navigateTo({ url })
}

onMounted(() => {
  updateDate()
  if (!userStore.isLoggedIn.value) {
    uni.reLaunch({ url: '/pages/login/login' })
  }
})
</script>

<style lang="scss" scoped>
.container {
  padding: 30rpx;
  background-color: #f5f7fa;
  min-height: 100vh;
}

.header {
  margin-bottom: 40rpx;
  
  .welcome {
    .greeting {
      font-size: 36rpx;
      font-weight: 700;
      color: #303133;
      display: block;
      margin-bottom: 10rpx;
    }
    
    .date {
      font-size: 26rpx;
      color: #909399;
    }
  }
}

.student-stats, .admin-stats {
  display: flex;
  gap: 20rpx;
  margin-bottom: 40rpx;
  
  .stat-card {
    flex: 1;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20rpx;
    padding: 30rpx;
    color: #fff;
    
    .stat-value {
      font-size: 48rpx;
      font-weight: 700;
      margin-bottom: 10rpx;
    }
    
    .stat-label {
      font-size: 24rpx;
      opacity: 0.9;
    }
  }
}

.activity-item {
  display: flex;
  align-items: center;
  padding: 20rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
  
  &:last-child {
    border-bottom: none;
  }
  
  .activity-icon {
    width: 60rpx;
    height: 60rpx;
    background-color: #f5f7fa;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 28rpx;
    margin-right: 20rpx;
  }
  
  .activity-content {
    flex: 1;
    
    .activity-title {
      font-size: 28rpx;
      color: #303133;
      display: block;
      margin-bottom: 8rpx;
    }
    
    .activity-time {
      font-size: 24rpx;
      color: #909399;
    }
  }
}
</style>
