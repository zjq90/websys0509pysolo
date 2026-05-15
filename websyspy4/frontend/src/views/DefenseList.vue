<template>
  <div class="defense-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>答辩列表</span>
        </div>
      </template>
      
      <el-table :data="defenses" v-loading="loading" border>
        <el-table-column prop="thesis_title" label="论文题目" min-width="200" />
        <el-table-column prop="student.user.real_name" label="学生姓名" width="120">
          <template #default="{ row }">{{ row.student?.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="student.student_id" label="学号" width="120">
          <template #default="{ row }">{{ row.student?.student_id }}</template>
        </el-table-column>
        <el-table-column prop="defense_type" label="答辩类型" width="100">
          <template #default="{ row }">
            <el-tag>{{ row.defense_type === 'thesis' ? '毕业论文' : '开题报告' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="defense_date" label="答辩日期" width="120">
          <template #default="{ row }">{{ row.defense_date || '-' }}</template>
        </el-table-column>
        <el-table-column prop="supervisor_status" label="导师审核" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.supervisor_status)">
              {{ getStatusText(row.supervisor_status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="department_status" label="院系审核" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.department_status)">
              {{ getStatusText(row.department_status) }}
            </el-tag>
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
const defenses = ref([])

const fetchDefenses = async () => {
  loading.value = true
  try {
    const res = await api.get('/defenses')
    defenses.value = res
  } catch (error) {
    console.error('获取答辩列表失败:', error)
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
  ElMessage.info(`查看答辩: ${row.thesis_title}`)
}

const handleAudit = (row) => {
  ElMessage.info(`审核答辩: ${row.thesis_title}`)
}

onMounted(() => {
  fetchDefenses()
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
