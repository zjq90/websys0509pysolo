<template>
  <div class="department-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>院系列表</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增院系
          </el-button>
        </div>
      </template>
      
      <el-table :data="departments" v-loading="loading" border>
        <el-table-column prop="code" label="院系代码" width="120" />
        <el-table-column prop="name" label="院系名称" width="200" />
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template #default="{ row }">{{ formatDate(row.created_at) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/request'

const loading = ref(false)
const departments = ref([])

const fetchDepartments = async () => {
  loading.value = true
  try {
    const res = await api.get('/departments')
    departments.value = res
  } catch (error) {
    console.error('获取院系列表失败:', error)
  } finally {
    loading.value = false
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString()
}

const handleAdd = () => {
  ElMessage.info('新增院系功能')
}

const handleEdit = (row) => {
  ElMessage.info(`编辑院系: ${row.name}`)
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除院系 ${row.name} 吗？`, '提示', {
      type: 'warning'
    })
    await api.delete(`/departments/${row.id}`)
    ElMessage.success('删除成功')
    fetchDepartments()
  } catch {
  }
}

onMounted(() => {
  fetchDepartments()
})
</script>

<style scoped lang="scss">
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: 600;
}
</style>
