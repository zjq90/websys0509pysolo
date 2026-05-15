<template>
  <div class="selection-schedule-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>互选计划</span>
          <el-button type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增计划
          </el-button>
        </div>
      </template>
      
      <el-table :data="schedules" v-loading="loading" border>
        <el-table-column prop="name" label="计划名称" width="200" />
        <el-table-column prop="academic_year" label="学年" width="120" />
        <el-table-column prop="start_time" label="开始时间" width="180">
          <template #default="{ row }">{{ formatDate(row.start_time) }}</template>
        </el-table-column>
        <el-table-column prop="end_time" label="结束时间" width="180">
          <template #default="{ row }">{{ formatDate(row.end_time) }}</template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ getStatusText(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="success" @click="handleViewSelections(row)">查看申请</el-button>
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
const schedules = ref([])

const fetchSchedules = async () => {
  loading.value = true
  try {
    const res = await api.get('/selection/schedules')
    schedules.value = res
  } catch (error) {
    console.error('获取互选计划失败:', error)
  } finally {
    loading.value = false
  }
}

const getStatusType = (status) => {
  const typeMap = {
    pending: 'info',
    active: 'success',
    closed: 'warning',
    completed: 'success'
  }
  return typeMap[status] || 'info'
}

const getStatusText = (status) => {
  const textMap = {
    pending: '待开始',
    active: '进行中',
    closed: '已关闭',
    completed: '已完成'
  }
  return textMap[status] || status
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString()
}

const handleAdd = () => {
  ElMessage.info('新增互选计划功能')
}

const handleEdit = (row) => {
  ElMessage.info(`编辑互选计划: ${row.name}`)
}

const handleViewSelections = (row) => {
  ElMessage.info(`查看申请: ${row.name}`)
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除互选计划 ${row.name} 吗？`, '提示', {
      type: 'warning'
    })
    await api.delete(`/selection/schedules/${row.id}`)
    ElMessage.success('删除成功')
    fetchSchedules()
  } catch {
  }
}

onMounted(() => {
  fetchSchedules()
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
