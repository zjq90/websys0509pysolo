<template>
  <view class="container">
    <view class="card story-card">
      <view class="card-title">📖 曼德尔的故事</view>
      
      <view class="story-section">
        <view class="section-icon">🎯</view>
        <view class="section-content">
          <text class="section-title">曼德尔是谁？</text>
          <text class="section-text">
            斯蒂芬·曼德尔（Stefan Mandel）是一位罗马尼亚数学家，他在20世纪60年代开发了一种彩票算法。
            当时，罗马尼亚的彩票头奖金额足以改变一个人的命运，但中奖概率却非常低。
          </text>
        </view>
      </view>

      <view class="story-section">
        <view class="section-icon">💡</view>
        <view class="section-content">
          <text class="section-title">他的发明</text>
          <text class="section-text">
            曼德尔的核心思想是：通过数学方法，将彩票的所有可能组合进行"冷凝"压缩，
            只保留那些概率较高的组合，从而大幅降低购买成本。
            他设计了一个复杂的算法，可以在数千种组合中筛选出最有可能中奖的号码。
          </text>
        </view>
      </view>

      <view class="story-section">
        <view class="section-icon">🏆</view>
        <view class="section-content">
          <text class="section-title">传奇战绩</text>
          <text class="section-text">
            他最著名的成就是在1992年，通过组织一个2000人的投资团队，
            购买了弗吉尼亚州彩票700万种组合中的550万种，成功中得头奖2700万美元！
            这是历史上最著名的一次彩票套利事件。
          </text>
        </view>
      </view>
    </view>

    <view class="card">
      <view class="card-title">⚙️ 算法原理</view>
      <view class="principle-list">
        <view class="principle-item">
          <view class="check-icon">✓</view>
          <text>从历史数据中提取高频号码，生成候选池</text>
        </view>
        <view class="principle-item">
          <view class="check-icon">✓</view>
          <text>基于奇偶比、区间分布、和值等条件过滤组合</text>
        </view>
        <view class="principle-item">
          <view class="check-icon">✓</view>
          <text>锁定高频号码作为"固定号"，仅保留少量变量</text>
        </view>
        <view class="principle-item">
          <view class="check-icon">✓</view>
          <text>将原1772万种组合压缩至数千种</text>
        </view>
      </view>
    </view>

    <view class="card warning-card">
      <view class="warning-header">
        <text class="warning-icon">⚠️</text>
        <text class="warning-title">重要提醒</text>
      </view>
      <view class="warning-content">
        <text>彩票本质是随机概率事件，没有任何算法可以保证中奖！</text>
        <text>本应用仅为娱乐和算法演示用途，请理性购彩，量力而行！</text>
      </view>
    </view>

    <view class="card">
      <view class="card-title">📊 双色球中奖概率</view>
      <view class="probability-table">
        <view class="table-header">
          <text class="header-cell">奖项</text>
          <text class="header-cell">中奖条件</text>
          <text class="header-cell">中奖概率</text>
        </view>
        <view class="table-row" v-for="item in probabilityData" :key="item.level">
          <text class="table-cell">{{ item.level }}</text>
          <text class="table-cell">{{ item.condition }}</text>
          <text class="table-cell">{{ item.probability }}</text>
        </view>
      </view>
      <view class="probability-tip">
        <text>💡 双色球一等奖的中奖概率约为1/1772万，相当于连续抛硬币24次都是正面的概率！</text>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      probabilityData: [
        { level: '一等奖', condition: '6+1', probability: '1/1772万' },
        { level: '二等奖', condition: '6+0', probability: '1/118万' },
        { level: '三等奖', condition: '5+1', probability: '1/10万' },
        { level: '四等奖', condition: '5+0/4+1', probability: '1/2302' },
        { level: '五等奖', condition: '4+0/3+1', probability: '1/129' },
        { level: '六等奖', condition: '蓝球', probability: '1/17' }
      ]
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
  padding: 30rpx;
  margin-bottom: 20rpx;
  box-shadow: 0 2rpx 12rpx rgba(0, 0, 0, 0.05);
}

.card-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 25rpx;
}

.story-section {
  display: flex;
  gap: 20rpx;
  margin-bottom: 30rpx;
}

.story-section:last-child {
  margin-bottom: 0;
}

.section-icon {
  width: 80rpx;
  height: 80rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 36rpx;
  flex-shrink: 0;
}

.section-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.section-title {
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
}

.section-text {
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.principle-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.principle-item {
  display: flex;
  align-items: flex-start;
  gap: 15rpx;
}

.check-icon {
  width: 40rpx;
  height: 40rpx;
  background: #67c23a;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #fff;
  font-size: 24rpx;
  font-weight: bold;
  flex-shrink: 0;
  margin-top: 4rpx;
}

.principle-item text {
  flex: 1;
  font-size: 28rpx;
  color: #666;
  line-height: 1.6;
}

.warning-card {
  background: linear-gradient(135deg, #fff7e6 0%, #ffedd5 100%);
  border: 2rpx solid #ffd591;
}

.warning-header {
  display: flex;
  align-items: center;
  gap: 15rpx;
  margin-bottom: 15rpx;
}

.warning-icon {
  font-size: 36rpx;
}

.warning-title {
  font-size: 30rpx;
  font-weight: bold;
  color: #fa8c16;
}

.warning-content {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.warning-content text {
  font-size: 26rpx;
  color: #d46b08;
  line-height: 1.6;
}

.probability-table {
  border: 1rpx solid #f0f0f0;
  border-radius: 12rpx;
  overflow: hidden;
}

.table-header {
  display: flex;
  background: #f5f7fa;
}

.header-cell {
  flex: 1;
  padding: 20rpx;
  font-size: 24rpx;
  font-weight: bold;
  color: #333;
  text-align: center;
  border-right: 1rpx solid #f0f0f0;
}

.header-cell:last-child {
  border-right: none;
}

.table-row {
  display: flex;
  border-top: 1rpx solid #f0f0f0;
}

.table-cell {
  flex: 1;
  padding: 20rpx 10rpx;
  font-size: 22rpx;
  color: #666;
  text-align: center;
  border-right: 1rpx solid #f0f0f0;
}

.table-cell:last-child {
  border-right: none;
}

.probability-tip {
  margin-top: 20rpx;
  padding: 20rpx;
  background: #f0f4ff;
  border-radius: 12rpx;
}

.probability-tip text {
  font-size: 24rpx;
  color: #667eea;
  line-height: 1.6;
}
</style>
