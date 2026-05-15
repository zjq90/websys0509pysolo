<template>
  <div class="degreeapplication-page">
    <el-card>
      <template #header>
        <span>学位申请</span>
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
  name: 'DegreeApplication',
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
.degreeapplication-page {
  max-width: 1200px;
}
</style>
