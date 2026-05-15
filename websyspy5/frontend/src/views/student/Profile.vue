<template>
  <div class="studentprofile-page">
    <el-card>
      <template #header>
        <span>个人信息</span>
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
  name: 'StudentProfile',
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
.studentprofile-page {
  max-width: 1200px;
}
</style>
