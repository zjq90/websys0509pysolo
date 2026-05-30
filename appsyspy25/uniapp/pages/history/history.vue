<template>
  <view class="container">
    <view class="card" v-for="record in records" :key="record.id">
      <view class="record-header">
        <view class="record-info">
          <text class="record-id">#{{ record.id }}</text>
          <text class="record-time">{{ formatTime(record.prediction_time) }}</text>
        </view>
        <view class="record-level">
          <text class="level-text">{{ record.compression_level === 'light' ? '轻度' : '深度' }}</text>
        </view>
      </view>
      
      <view class="balls-row">
        <view 
          v-for="ball in record.red_balls" 
          :key="ball"
          class="small-ball ball-red"
        >
          {{ ball }}
        </view>
        <view class="small-ball ball-blue">{{ record.blue_ball }}</view>
      </view>

      <view class="hit-status">
        <view v-if="record.checked" class="hit-info" :class="getHitClass(record)">
          <text>命中红球{{ record.hit_red_count }}个</text>
          <text v-if="record.hit_blue"> + 蓝球</text>
        </view>
        <view v-else class="hit-info unchecked">
          <text>未检测</text>
        </view>
        <button class="check-btn" @click="checkHit(record.id)">检测命中</button>
      </view>
    </view>

    <view class="load-more" v-if="hasMore">
      <button class="load-btn" @click="loadMore" :loading="loading">加载更多</button>
    </view>
  </view>
</template>

<script>
import { getPredictionRecords, checkPredictionHit } from '@/utils/api.js'

export default {
  data() {
    return {
      records: [],
      page: 1,
      pageSize: 10,
      total: 0,
      loading: false,
      hasMore: true
    }
  },
  onShow() {
    this.page = 1
    this.records = []
    this.fetchRecords()
  },
  methods: {
    async fetchRecords() {
      this.loading = true
      try {
        const res = await getPredictionRecords(this.page, this.pageSize)
        if (res.success) {
          if (this.page === 1) {
            this.records = res.data.records
          } else {
            this.records = [...this.records, ...res.data.records]
          }
          this.total = res.data.total
          this.hasMore = this.records.length < this.total
        }
      } catch (e) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      } finally {
        this.loading = false
      }
    },
    loadMore() {
      if (!this.loading && this.hasMore) {
        this.page++
        this.fetchRecords()
      }
    },
    formatTime(time) {
      const date = new Date(time)
      return date.toLocaleString('zh-CN')
    },
    getHitClass(record) {
      if (record.hit_red_count >= 5 || (record.hit_red_count >= 4 && record.hit_blue)) {
        return 'hit-good'
      } else if (record.hit_red_count >= 3 || record.hit_blue) {
        return 'hit-normal'
      }
      return 'hit-bad'
    },
    async checkHit(id) {
      try {
        const res = await checkPredictionHit(id)
        if (res.success) {
          uni.showToast({
            title: `命中红球${res.data.hit_red_count}个${res.data.hit_blue ? '+蓝球' : ''}`,
            icon: 'none'
          })
          this.fetchRecords()
        }
      } catch (e) {
        uni.showToast({
          title: '检测失败',
          icon: 'none'
        })
      }
    }
  }
}
</script>

<style scoped>
.container {
  padding: 20rpx;
}

.card {
  background: #fff;
  border-radius: 16rpx;
  padding: 25rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.05);
}

.record-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.record-info {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.record-id {
  font-size: 24rpx;
  color: #999;
}

.record-time {
  font-size: 26rpx;
  color: #666;
}

.record-level {
  background: #f0f4ff;
  padding: 8rpx 16rpx;
  border-radius: 20rpx;
}

.level-text {
  font-size: 24rpx;
  color: #667eea;
}

.balls-row {
  display: flex;
  align-items: center;
  gap: 10rpx;
  margin-bottom: 20rpx;
}

.small-ball {
  width: 56rpx;
  height: 56rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  font-weight: bold;
}

.ball-red {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
  color: #fff;
}

.ball-blue {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
  color: #fff;
}

.hit-status {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 15rpx;
  border-top: 1rpx solid #f0f0f0;
}

.hit-info {
  font-size: 26rpx;
  padding: 8rpx 16rpx;
  border-radius: 8rpx;
}

.hit-good {
  background: #f0f9eb;
  color: #67c23a;
}

.hit-normal {
  background: #fdf6ec;
  color: #e6a23c;
}

.hit-bad {
  background: #f5f7fa;
  color: #909399;
}

.unchecked {
  background: #f5f7fa;
  color: #909399;
}

.check-btn {
  font-size: 24rpx;
  padding: 10rpx 20rpx;
  background: #667eea;
  color: #fff;
  border-radius: 8rpx;
  border: none;
}

.load-more {
  padding: 20rpx;
  text-align: center;
}

.load-btn {
  padding: 20rpx 60rpx;
  background: #f5f5f5;
  color: #666;
  border: none;
  border-radius: 50rpx;
  font-size: 28rpx;
}
</style>
