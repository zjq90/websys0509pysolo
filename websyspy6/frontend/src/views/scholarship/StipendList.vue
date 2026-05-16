<template>
  <div class="stipend-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>助学金申请</span>
        </div>
      </template>
      <el-table :data="stipendTypes" style="width: 100%">
        <el-table-column prop="name" label="助学金名称" />
        <el-table-column prop="category" label="类别" />
        <el-table-column prop="amount" label="金额">
          <template #default="{ row }">
            ¥{{ row.amount }}
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="120">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleApply(row)" :disabled="!row.is_active">
              申请
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const stipendTypes = ref([
  { id: 1, name: '国家助学金', category: '国家级', amount: 6000, description: '面向家庭经济困难学生', is_active: true },
  { id: 2, name: '学校助学金', category: '校级', amount: 3000, description: '学校设立的助学金', is_active: true }
])

const handleApply = (row) => {
  ElMessage.success('申请功能开发中')
}

onMounted(async () => {
  try {
    const res = await request.get('/api/scholarship/stipend/types')
    if (res.data) {
      stipendTypes.value = res.data
    }
  } catch (e) {
    console.log('使用模拟数据')
  }
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
