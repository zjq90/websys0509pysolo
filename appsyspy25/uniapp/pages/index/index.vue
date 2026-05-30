<template>
  <view class="container">
    <view class="card">
      <view class="card-title">🎯 号码生成</view>
      
      <view class="settings">
        <view class="setting-item">
          <text class="label">压缩等级</text>
          <picker :range="compressionLevels" :value="compressionIndex" @change="onCompressionChange">
            <view class="picker">
              {{ compressionLevels[compressionIndex] }}
              <text class="arrow">▼</text>
            </view>
          </picker>
        </view>
        
        <view class="setting-item">
          <text class="label">生成组数</text>
          <view class="num-control">
            <button class="num-btn" @click="decreaseNum" :disabled="numPredictions <= 1">-</button>
            <text class="num-display">{{ numPredictions }}</text>
            <button class="num-btn" @click="increaseNum" :disabled="numPredictions >= 10">+</button>
          </view>
        </view>
      </view>

      <view class="btn-group">
        <button class="btn btn-primary" @click="generateNumbers" :loading="generating">
          一键生成推测号码
        </button>
      </view>

      <view v-if="result" class="result-info">
        <view class="info-box">
          <text class="info-text">压缩等级: {{ compressionLevels[compressionIndex] }}</text>
          <text class="info-text">候选组合数: {{ result.combination_count }}</text>
        </view>
      </view>
    </view>

    <view v-if="result" class="card">
      <view class="card-header">
        <text class="card-title">📋 预测结果</text>
        <text class="time">{{ formatTime(result.prediction_time) }}</text>
      </view>

      <view class="predictions">
        <view 
          v-for="(pred, index) in result.predictions" 
          :key="index"
          class="prediction-item"
        >
          <view class="prediction-header">
            <text class="prediction-number">第{{ index + 1 }}组</text>
            <text class="edit-btn" @click="editPrediction(index)">手动调整</text>
          </view>
          <view class="balls">
            <view 
              v-for="(ball, bIndex) in pred.red_balls" 
              :key="bIndex"
              class="ball ball-red"
            >
              {{ ball }}
            </view>
            <text class="divider">+</text>
            <view class="ball ball-blue">{{ pred.blue_ball }}</view>
          </view>
        </view>
      </view>
    </view>

    <view v-if="showEditPopup" class="popup-mask" @click="showEditPopup = false">
      <view class="edit-popup" @click.stop>
        <view class="popup-header">
          <text class="popup-title">手动调整号码</text>
          <text class="close-btn" @click="showEditPopup = false">×</text>
        </view>
        
        <view class="edit-section">
          <text class="section-title">红球 (选择6个)</text>
          <view class="ball-selector">
            <view
              v-for="num in 33"
              :key="num"
              class="select-ball"
              :class="{ selected: editingRed.includes(num), red: true }"
              @click="toggleRed(num)"
            >
              {{ num }}
            </view>
          </view>
          <text class="selected-info" v-if="editingRed.length > 0">
            已选: {{ [...editingRed].sort((a, b) => a - b).join(', ') }} ({{ editingRed.length }}/6)
          </text>
        </view>

        <view class="edit-section">
          <text class="section-title">蓝球 (选择1个)</text>
          <view class="ball-selector">
            <view
              v-for="num in 16"
              :key="num"
              class="select-ball"
              :class="{ selected: editingBlue === num, blue: true }"
              @click="editingBlue = num"
            >
              {{ num }}
            </view>
          </view>
        </view>

        <view class="popup-footer">
          <button class="btn btn-cancel" @click="showEditPopup = false">取消</button>
          <button class="btn btn-primary" @click="saveEdit">确定</button>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { generatePredictions } from '@/utils/api.js'

export default {
  data() {
    return {
      compressionLevels: ['轻度压缩', '深度压缩'],
      compressionIndex: 0,
      numPredictions: 5,
      generating: false,
      result: null,
      showEditPopup: false,
      editingIndex: -1,
      editingRed: [],
      editingBlue: null
    }
  },
  methods: {
    onCompressionChange(e) {
      this.compressionIndex = e.detail.value
    },
    decreaseNum() {
      if (this.numPredictions > 1) {
        this.numPredictions--
      }
    },
    increaseNum() {
      if (this.numPredictions < 10) {
        this.numPredictions++
      }
    },
    async generateNumbers() {
      this.generating = true
      try {
        const level = this.compressionIndex === 0 ? 'light' : 'deep'
        const res = await generatePredictions({
          compression_level: level,
          num_predictions: this.numPredictions
        })
        if (res.success) {
          this.result = res.data
          uni.showToast({
            title: '生成成功',
            icon: 'success'
          })
        }
      } catch (e) {
        uni.showToast({
          title: '生成失败',
          icon: 'none'
        })
      } finally {
        this.generating = false
      }
    },
    formatTime(time) {
      const date = new Date(time)
      return date.toLocaleString('zh-CN')
    },
    editPrediction(index) {
      this.editingIndex = index
      this.editingRed = [...this.result.predictions[index].red_balls]
      this.editingBlue = this.result.predictions[index].blue_ball
      this.showEditPopup = true
    },
    toggleRed(num) {
      const index = this.editingRed.indexOf(num)
      if (index > -1) {
        this.editingRed.splice(index, 1)
      } else if (this.editingRed.length < 6) {
        this.editingRed.push(num)
      }
    },
    saveEdit() {
      if (this.editingRed.length !== 6) {
        uni.showToast({
          title: '请选择6个红球',
          icon: 'none'
        })
        return
      }
      if (!this.editingBlue) {
        uni.showToast({
          title: '请选择蓝球',
          icon: 'none'
        })
        return
      }
      this.result.predictions[this.editingIndex].red_balls = [...this.editingRed].sort((a, b) => a - b)
      this.result.predictions[this.editingIndex].blue_ball = this.editingBlue
      this.showEditPopup = false
      uni.showToast({
        title: '修改成功',
        icon: 'success'
      })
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

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.card-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.time {
  font-size: 24rpx;
  color: #999;
}

.settings {
  margin-bottom: 30rpx;
}

.setting-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
}

.setting-item:last-child {
  border-bottom: none;
}

.label {
  font-size: 28rpx;
  color: #333;
}

.picker {
  display: flex;
  align-items: center;
  font-size: 28rpx;
  color: #667eea;
}

.arrow {
  margin-left: 10rpx;
  font-size: 20rpx;
}

.num-control {
  display: flex;
  align-items: center;
  gap: 20rpx;
}

.num-btn {
  width: 60rpx;
  height: 60rpx;
  border-radius: 50%;
  background: #f5f5f5;
  border: none;
  font-size: 32rpx;
  color: #333;
  padding: 0;
  line-height: 60rpx;
}

.num-btn:disabled {
  opacity: 0.5;
}

.num-display {
  font-size: 32rpx;
  font-weight: bold;
  color: #667eea;
  min-width: 60rpx;
  text-align: center;
}

.btn-group {
  margin-top: 20rpx;
}

.btn {
  width: 100%;
  height: 88rpx;
  border-radius: 44rpx;
  font-size: 30rpx;
  border: none;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
}

.btn-primary:disabled {
  opacity: 0.7;
}

.result-info {
  margin-top: 20rpx;
}

.info-box {
  background: #f0f4ff;
  padding: 20rpx;
  border-radius: 12rpx;
}

.info-text {
  display: block;
  font-size: 26rpx;
  color: #667eea;
  line-height: 1.6;
}

.predictions {
  margin-top: 10rpx;
}

.prediction-item {
  padding: 25rpx;
  border: 2rpx solid #f0f0f0;
  border-radius: 12rpx;
  margin-bottom: 20rpx;
  background: #fafafa;
}

.prediction-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.prediction-number {
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
}

.edit-btn {
  font-size: 24rpx;
  color: #667eea;
}

.balls {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 12rpx;
}

.ball {
  width: 70rpx;
  height: 70rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28rpx;
  font-weight: bold;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.15);
}

.ball-red {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
  color: #fff;
}

.ball-blue {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
  color: #fff;
}

.divider {
  font-size: 32rpx;
  font-weight: bold;
  color: #999;
  margin: 0 10rpx;
}

.edit-popup {
  width: 650rpx;
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
}

.popup-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30rpx;
}

.popup-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.close-btn {
  font-size: 48rpx;
  color: #999;
  line-height: 1;
}

.edit-section {
  margin-bottom: 30rpx;
}

.section-title {
  display: block;
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.ball-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 12rpx;
}

.select-ball {
  width: 56rpx;
  height: 56rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24rpx;
  border: 2rpx solid #ddd;
  background: #fff;
  color: #333;
}

.select-ball.red.selected {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
  color: #fff;
  border-color: #ff6b6b;
}

.select-ball.blue.selected {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
  color: #fff;
  border-color: #4dabf7;
}

.selected-info {
  display: block;
  margin-top: 15rpx;
  font-size: 24rpx;
  color: #666;
}

.popup-footer {
  display: flex;
  gap: 20rpx;
  margin-top: 30rpx;
}

.btn-cancel {
  flex: 1;
  background: #f5f5f5;
  color: #666;
}

.popup-mask {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}
</style>
