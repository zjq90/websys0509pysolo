
<template>
  <view class="card">
    <view v-if="title" class="card-header">
      <text class="card-title">{{ title }}</text>
      <text v-if="extra" class="card-extra">{{ extra }}</text>
    </view>
    <view class="card-body">
      <slot></slot>
    </view>
  </view>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    default: ''
  },
  extra: {
    type: String,
    default: ''
  }
})
</script>

<style lang="scss" scoped>
.card {
  background-color: #fff;
  border-radius: 16rpx;
  margin-bottom: 20rpx;
  overflow: hidden;

  .card-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 30rpx;
    border-bottom: 1rpx solid #f0f0f0;

    .card-title {
      font-size: 30rpx;
      font-weight: 600;
      color: #303133;
    }

    .card-extra {
      font-size: 26rpx;
      color: #909399;
    }
  }

  .card-body {
    padding: 30rpx;
  }
}
</style>
