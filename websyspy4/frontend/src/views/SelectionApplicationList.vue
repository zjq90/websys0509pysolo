<template>
  <div class="selection-application-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>申请列表</span>
        </div>
      </template>
      
      <el-table :data="applications" v-loading="loading" border>
        <el-table-column prop="schedule.name" label="互选计划" width="180">
          <template #default="{ row }">{{ row.schedule?.name }}</template>
        </el-table-column>
        <el-table-column prop="student.user.real_name" label="学生姓名" width="120">
          <template #default="{ row }">{{ row.student?.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="student.student_id" label="学号" width="120">
          <template #default="{ row }">{{ row.student?.student_id }}</template>
        </el-table-column>
        <el-table-column prop="supervisor.user.real_name" label="导师姓名" width="120">
          <template #default="{ row }">{{ row.supervisor?.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="priority" label="志愿优先级" width="100" />
        <el-table-column prop="supervisor_status" label="导师审核" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.supervisor_status)">{{ getStatusText(row.supervisor_status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="department_status" label="院系审核" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.department_status)">{{ getStatusText(row.department_status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="final_status" label="最终状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.final_status)">{{ getStatusText(row.final_status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看</el-button>
            <el-button size="small" type="primary" @click="handleAudit(row)">审核</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/request'

const loading = ref(false)
const applications = ref([])

const fetchApplications = async () => {
  loading.value = true
  try {
    const res = await api.get('/selection/applications')
    applications.value = res
  } catch (error) {
    console.error('获取申请列表失败:', error)
  } finally {
    loading.value = false
  }
}

const getStatusType = (status) => {
  const typeMap = {
    pending: 'warning',
    approved: 'success',
    rejected: 'danger'
  }
  return typeMap[status] || 'info'
}

const getStatusText = (status) => {
  const textMap = {
    pending: '待审核',
    approved: '通过',
    rejected: '拒绝'
  }
  return textMap[status] || status
}

const handleView = (row) => {
  ElMessage.info(`查看申请详情`)
}

const handleAudit = (row) => {
  ElMessage.info(`审核申请`)
}

onMounted(() => {
  fetchApplications()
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
