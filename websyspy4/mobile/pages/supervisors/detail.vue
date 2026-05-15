<template>
  <view class="container">
    <view class="profile-card" v-if="supervisor">
      <view class="avatar-section">
        <view class="avatar">{{ supervisor.user?.real_name?.charAt(0) || '导' }}</view>
        <view class="basic-info">
          <view class="name">{{ supervisor.user?.real_name }}</view>
          <view class="title">{{ supervisor.title || '副教授' }}</view>
          <view class="department">{{ supervisor.department?.name }}</view>
        </view>
      </view>
      
      <view class="info-section">
        <view class="section-title">研究方向</view>
        <view class="section-content">{{ supervisor.research_area || '人工智能、机器学习' }}</view>
      </view>
      
      <view class="info-section">
        <view class="section-title">个人简介</view>
        <view class="section-content">{{ supervisor.bio || '博士生导师，从事计算机科学与技术研究多年，发表多篇高水平论文。' }}</view>
      </view>
      
      <view class="info-section">
        <view class="section-title">招生信息</view>
        <view class="section-content">
          <view class="stat-row">
            <text>可招学生数：</text>
            <text class="highlight">{{ supervisor.max_students || 5 }}人</text>
          </view>
          <view class="stat-row">
            <text>已招学生数：</text>
            <text class="highlight">{{ supervisor.current_students || 0 }}人</text>
          </view>
        </view>
      </view>
      
      <view class="action-section" v-if="user?.role === 'student'">
        <button class="btn-apply" @click="handleApply">申请导师</button>
      </view>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      supervisor: null,
      user: null
    }
  },
  onLoad(options) {
    this.user = uni.getStorageSync('user')
    if (options.id) {
      this.fetchSupervisorDetail(options.id)
    }
  },
  methods: {
    async fetchSupervisorDetail(id) {
      try {
        uni.showLoading({ title: '加载中...' })
        const res = await request({
          url: `/supervisors/${id}`,
          method: 'GET'
        })
        this.supervisor = res
      } catch (err) {
        console.error(err)
        uni.showToast({ title: '加载失败', icon: 'none' })
      } finally {
        uni.hideLoading()
      }
    },
    handleApply() {
      uni.navigateTo({
        url: `/pages/selection/apply?supervisor_id=${this.supervisor.id}`
      })
    }
  }
}
</script>

<style scoped>
.container {
  padding: 20rpx;
  background: #f5f5f5;
  min-height: 100vh;
}

.profile-card {
  background: #fff;
  border-radius: 20rpx;
  overflow: hidden;
}

.avatar-section {
  padding: 40rpx 30rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  gap: 30rpx;
}

.avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.3);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 48rpx;
  color: #fff;
  font-weight: 600;
}

.basic-info {
  flex: 1;
}

.name {
  font-size: 36rpx;
  font-weight: 600;
  color: #fff;
  margin-bottom: 10rpx;
}

.title {
  font-size: 26rpx;
  color: rgba(255, 255, 255, 0.9);
  margin-bottom: 8rpx;
}

.department {
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.8);
}

.info-section {
  padding: 30rpx;
  border-bottom: 1px solid #f0f0f0;
}

.info-section:last-child {
  border-bottom: none;
}

.section-title {
  font-size: 28rpx;
  font-weight: 600;
  color: #333;
  margin-bottom: 20rpx;
}

.section-content {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.stat-row {
  display: flex;
  justify-content: space-between;
  padding: 10rpx 0;
}

.highlight {
  color: #667eea;
  font-weight: 600;
}

.action-section {
  padding: 30rpx;
}

.btn-apply {
  width: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  border-radius: 50rpx;
  padding: 25rpx 0;
  font-size: 30rpx;
  font-weight: 600;
}
</style>
