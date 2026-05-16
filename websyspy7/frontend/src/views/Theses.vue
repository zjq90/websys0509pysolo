<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">论文管理</span>
    </div>
    
    <el-table :data="theses" border style="width: 100%">
      <el-table-column prop="title" label="论文题目" min-width="200" />
      <el-table-column prop="student_no" label="学号" width="120" />
      <el-table-column prop="discipline_name" label="学科" width="150" />
      <el-table-column prop="keywords" label="关键词" width="150" show-overflow-tooltip />
      <el-table-column prop="submission_date" label="提交日期" width="120" />
      <el-table-column prop="status" label="状态" width="120">
        <template #default="{ row }">
          <el-tag :type="getStatusType(row.status)">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { thesisAPI } from '@/api'

const theses = ref([])

const loadTheses = async () => {
  try {
    const res = await thesisAPI.getAll()
    theses.value = res.data
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const getStatusType = (status) => {
  const types = { '待评审': 'warning', '评审中': 'primary', '已通过': 'success', '未通过': 'danger' }
  return types[status] || 'info'
}

onMounted(() => {
  loadTheses()
})
</script>
