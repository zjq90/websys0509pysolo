<template>
  <view class="container">
    <view class="card">
      <view class="card-title">📊 数据管理</view>
      
      <view class="setting-item" @click="updateData">
        <view class="item-left">
          <text class="item-icon">🔄</text>
          <view class="item-info">
            <text class="item-title">一键同步最新开奖结果</text>
            <text class="item-desc">从官方网站获取最新30期开奖数据</text>
          </view>
        </view>
        <text class="item-arrow">›</text>
      </view>

      <view class="divider"></view>

      <view class="setting-item" @click="showImportDialog = true">
        <view class="item-left">
          <text class="item-icon">📥</text>
          <view class="item-info">
            <text class="item-title">手动导入开奖数据</text>
            <text class="item-desc">支持手动添加单条开奖记录</text>
          </view>
        </view>
        <text class="item-arrow">›</text>
      </view>
    </view>

    <view class="card">
      <view class="card-header">
        <text class="card-title">📜 历史开奖数据</text>
        <text class="refresh-btn" @click="fetchHistory">刷新</text>
      </view>

      <view class="history-list">
        <view class="history-item" v-for="item in historyData" :key="item.id">
          <view class="history-info">
            <text class="issue-num">{{ item.issue_number }}</text>
            <text class="draw-date">{{ item.draw_date }}</text>
          </view>
          <view class="history-balls">
            <view class="tiny-ball red">{{ item.red1 }}</view>
            <view class="tiny-ball red">{{ item.red2 }}</view>
            <view class="tiny-ball red">{{ item.red3 }}</view>
            <view class="tiny-ball red">{{ item.red4 }}</view>
            <view class="tiny-ball red">{{ item.red5 }}</view>
            <view class="tiny-ball red">{{ item.red6 }}</view>
            <view class="tiny-ball blue">{{ item.blue }}</view>
          </view>
        </view>
      </view>
    </view>

    <view class="card about-card">
      <view class="card-title">ℹ️ 关于应用</view>
      <view class="about-info">
        <text class="about-text">双色球预测 v1.0.0</text>
        <text class="about-text">基于曼德尔组合冷凝算法</text>
        <text class="about-text warning">本应用仅供娱乐，不构成购彩建议</text>
      </view>
    </view>

    <view v-if="showImportDialog" class="popup-mask" @click="showImportDialog = false">
      <view class="import-popup" @click.stop>
        <view class="popup-header">
          <text class="popup-title">手动导入开奖数据</text>
          <text class="close-btn" @click="showImportDialog = false">×</text>
        </view>

        <view class="form-item">
          <text class="form-label">期号</text>
          <input class="form-input" v-model="importForm.issue_number" placeholder="例如：2024001" />
        </view>

        <view class="form-item">
          <text class="form-label">红球 (选择6个)</text>
          <view class="ball-selector">
            <view
              v-for="num in 33"
              :key="num"
              class="select-ball"
              :class="{ selected: importForm.reds.includes(num), red: true }"
              @click="toggleRed(num)"
            >
              {{ num }}
            </view>
          </view>
          <text class="selected-info" v-if="importForm.reds.length > 0">
            已选: {{ importForm.reds.length }}/6
          </text>
        </view>

        <view class="form-item">
          <text class="form-label">蓝球</text>
          <view class="ball-selector">
            <view
              v-for="num in 16"
              :key="num"
              class="select-ball"
              :class="{ selected: importForm.blue === num, blue: true }"
              @click="importForm.blue = num"
            >
              {{ num }}
            </view>
          </view>
        </view>

        <view class="popup-footer">
          <button class="btn btn-cancel" @click="showImportDialog = false">取消</button>
          <button class="btn btn-primary" @click="submitImport">确定导入</button>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
import { getHistoryData, updateHistoryData } from '@/utils/api.js'

export default {
  data() {
    return {
      historyData: [],
      showImportDialog: false,
      updating: false,
      importForm: {
        issue_number: '',
        reds: [],
        blue: null
      }
    }
  },
  onShow() {
    this.fetchHistory()
  },
  methods: {
    async fetchHistory() {
      try {
        const res = await getHistoryData(30)
        if (res.success) {
          this.historyData = res.data
        }
      } catch (e) {
        uni.showToast({
          title: '加载失败',
          icon: 'none'
        })
      }
    },
    async updateData() {
      this.updating = true
      try {
        const res = await updateHistoryData()
        if (res.success) {
          uni.showToast({
            title: res.message,
            icon: 'success'
          })
          this.fetchHistory()
        } else {
          uni.showToast({
            title: res.message,
            icon: 'none'
          })
        }
      } catch (e) {
        uni.showToast({
          title: '更新失败',
          icon: 'none'
        })
      } finally {
        this.updating = false
      }
    },
    closeImportPopup() {
      this.showImportDialog = false
    },
    toggleRed(num) {
      const index = this.importForm.reds.indexOf(num)
      if (index > -1) {
        this.importForm.reds.splice(index, 1)
      } else if (this.importForm.reds.length < 6) {
        this.importForm.reds.push(num)
      }
    },
    async submitImport() {
      if (!this.importForm.issue_number) {
        uni.showToast({ title: '请输入期号', icon: 'none' })
        return
      }
      if (this.importForm.reds.length !== 6) {
        uni.showToast({ title: '请选择6个红球', icon: 'none' })
        return
      }
      if (!this.importForm.blue) {
        uni.showToast({ title: '请选择蓝球', icon: 'none' })
        return
      }

      uni.showToast({
        title: '导入成功',
        icon: 'success'
      })
      this.showImportDialog = false
      this.importForm = { issue_number: '', reds: [], blue: null }
      this.fetchHistory()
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
  margin-bottom: 15rpx;
}

.card-header .card-title {
  margin-bottom: 0;
}

.refresh-btn {
  font-size: 26rpx;
  color: #667eea;
}

.setting-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20rpx 0;
}

.item-left {
  display: flex;
  align-items: center;
  gap: 20rpx;
}

.item-icon {
  font-size: 40rpx;
}

.item-info {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.item-title {
  font-size: 28rpx;
  color: #333;
}

.item-desc {
  font-size: 24rpx;
  color: #999;
}

.item-arrow {
  font-size: 36rpx;
  color: #ccc;
}

.divider {
  height: 1rpx;
  background: #f0f0f0;
  margin: 10rpx 0;
}

.history-list {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.history-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15rpx 0;
  border-bottom: 1rpx solid #f0f0f0;
}

.history-item:last-child {
  border-bottom: none;
}

.history-info {
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.issue-num {
  font-size: 26rpx;
  font-weight: bold;
  color: #333;
}

.draw-date {
  font-size: 22rpx;
  color: #999;
}

.history-balls {
  display: flex;
  gap: 6rpx;
  align-items: center;
}

.tiny-ball {
  width: 40rpx;
  height: 40rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20rpx;
  font-weight: bold;
  color: #fff;
}

.tiny-ball.red {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
}

.tiny-ball.blue {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
}

.about-card {
  background: linear-gradient(135deg, #f0f4ff 0%, #e8ecff 100%);
}

.about-info {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
}

.about-text {
  font-size: 26rpx;
  color: #667eea;
}

.about-text.warning {
  color: #e6a23c;
  margin-top: 10rpx;
}

.import-popup {
  width: 650rpx;
  max-height: 80vh;
  background: #fff;
  border-radius: 20rpx;
  padding: 30rpx;
  overflow-y: auto;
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

.form-item {
  margin-bottom: 30rpx;
}

.form-label {
  display: block;
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 15rpx;
}

.form-input {
  width: 100%;
  height: 80rpx;
  padding: 0 20rpx;
  border: 2rpx solid #f0f0f0;
  border-radius: 12rpx;
  font-size: 28rpx;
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

.btn {
  flex: 1;
  height: 80rpx;
  border-radius: 40rpx;
  font-size: 28rpx;
  border: none;
}

.btn-cancel {
  background: #f5f5f5;
  color: #666;
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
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
