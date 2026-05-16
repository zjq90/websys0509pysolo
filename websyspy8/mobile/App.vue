<script setup>
import { onLaunch, onShow, onHide } from '@dcloudio/uni-app'

onLaunch(() => {
  console.log('App Launch')
})

onShow(() => {
  console.log('App Show')
})

onHide(() => {
  console.log('App Hide')
})
</script>

<style>
@import url('./uni.scss');

page {
  background-color: #f5f5f5;
  font-size: 28rpx;
  color: #333;
}
</style>
