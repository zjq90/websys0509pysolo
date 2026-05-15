<template>
  <div class="thesisreview-page">
    <el-card>
      <template #header>
        <span>论文审核</span>
      </template>
      <div style="padding: 20px; text-align: center;">
        <el-empty description="页面加载中..." />
      </div>
    </el-card>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'


export default {
  name: 'ThesisReview',
  setup() {
    const loading = ref(true)
    
    onMounted(() => {
      setTimeout(() => {
        loading.value = false
      }, 500)
    })
    
    return {
      loading
    }
  }
}
</script>

<style scoped>
.thesisreview-page {
  max-width: 1200px;
}
</style>
