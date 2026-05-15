
<template>
  <view :class="['status-tag', type]">
    <text>{{ text }}</text>
  </view>
</template>

<script setup>
defineProps({
  text: {
    type: String,
    default: ''
  },
  type: {
    type: String,
    default: 'default' // default, primary, success, warning, danger
  }
})
</script>

<style lang="scss" scoped>
.status-tag {
  display: inline-block;
  padding: 8rpx 20rpx;
  border-radius: 20rpx;
  font-size: 24rpx;

  &.default {
    background-color: #f5f7fa;
    color: #909399;
  }

  &.primary {
    background-color: #ecf5ff;
    color: #409eff;
  }

  &.success {
    background-color: #f0f9eb;
    color: #67c23a;
  }

  &.warning {
    background-color: #fdf6ec;
    color: #e6a23c;
  }

  &.danger {
    background-color: #fef0f0;
    color: #f56c6c;
  }
}
</style>
