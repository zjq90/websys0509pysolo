<template>
  <view class="container">
    <view class="search-section">
      <input 
        v-model="searchKeyword" 
        class="search-input" 
        placeholder="搜索导师姓名、研究方向"
        @input="handleSearch"
      />
    </view>
    
    <view class="supervisor-list" v-if="supervisors.length > 0">
      <view 
        class="supervisor-card" 
        v-for="supervisor in supervisors" 
        :key="supervisor.id"
        @click="goToDetail(supervisor)"
      >
        <view class="avatar-wrapper">
          <view class="avatar">
            {{ supervisor.user?.real_name?.charAt(0) || '导' }}
          </view>
        </view>
        <view class="supervisor-info">
          <view class="name-row">
            <text class="name">{{ supervisor.user?.real_name }}</text>
            <text class="title">{{ supervisor.title }}</text>
          </view>
          <view class="department">{{ supervisor.department?.name }}</view>
          <view class="research">
            <text class="label">研究方向：</text>
            {{ supervisor.research_direction || '暂无' }}
          </view>
        </view>
        <view class="arrow">
          <text>›</text>
        </view>
      </view>
    </view>
    
    <view class="empty-state" v-else>
      <text class="empty-icon">📭</text>
      <text class="empty-text">暂无导师数据</text>
    </view>
  </view>
</template>

<script>
import request from '@/utils/request.js'

export default {
  data() {
    return {
      searchKeyword: '',
      supervisors: [],
      loading: false
    }
  },
  onLoad() {
    this.fetchSupervisors()
  },
  onPullDownRefresh() {
    this.fetchSupervisors().finally(() => {
      uni.stopPullDownRefresh()
    })
  },
  methods: {
    async fetchSupervisors() {
      this.loading = true
      try {
        const res = await request({
          url: '/supervisors/showcase',
          method: 'GET'
        })
        this.supervisors = res
      } catch (err) {
        console.error(err)
      } finally {
        this.loading = false
      }
    },
    handleSearch() {
      // 搜索功能
    },
    goToDetail(supervisor) {
      uni.navigateTo({
        url: `/pages/supervisors/detail?id=${supervisor.id}`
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

.search-section {
  margin-bottom: 20rpx;
}

.search-input {
  width: 100%;
  height: 80rpx;
  background: #fff;
  border-radius: 12rpx;
  padding: 0 30rpx;
  font-size: 28rpx;
  box-sizing: border-box;
}

.supervisor-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.supervisor-card {
  display: flex;
  align-items: center;
  gap: 20rpx;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}

.avatar-wrapper {
  flex-shrink: 0;
}

.avatar {
  width: 100rpx;
  height: 100rpx;
  border-radius: 50%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  font-size: 40rpx;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
}

.supervisor-info {
  flex: 1;
}

.name-row {
  display: flex;
  align-items: center;
  gap: 15rpx;
  margin-bottom: 10rpx;
}

.name {
  font-size: 32rpx;
  font-weight: 600;
  color: #333;
}

.title {
  font-size: 24rpx;
  color: #667eea;
  background: rgba(102, 126, 234, 0.1);
  padding: 4rpx 12rpx;
  border-radius: 6rpx;
}

.department {
  font-size: 26rpx;
  color: #666;
  margin-bottom: 8rpx;
}

.research {
  font-size: 24rpx;
  color: #999;
  line-height: 1.5;
}

.label {
  color: #666;
}

.arrow {
  color: #ccc;
  font-size: 40rpx;
}

.empty-state {
  text-align: center;
  padding: 100rpx 0;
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
