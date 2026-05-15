<template>
  <div class="supervision-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>指导关系列表</span>
        </div>
      </template>
      
      <el-table :data="supervisions" v-loading="loading" border>
        <el-table-column prop="student.user.real_name" label="学生姓名" width="120">
          <template #default="{ row }">{{ row.student?.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="student.student_id" label="学号" width="120">
          <template #default="{ row }">{{ row.student?.student_id }}</template>
        </el-table-column>
        <el-table-column prop="supervisor.user.real_name" label="导师姓名" width="120">
          <template #default="{ row }">{{ row.supervisor?.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="supervision_type" label="指导类型" width="120" />
        <el-table-column prop="start_date" label="开始日期" width="120">
          <template #default="{ row }">{{ row.start_date || '-' }}</template>
        </el-table-column>
        <el-table-column prop="end_date" label="结束日期" width="120">
          <template #default="{ row }">{{ row.end_date || '-' }}</template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'active' ? 'success' : 'info'">
              {{ row.status === 'active' ? '有效' : '已结束' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看</el-button>
            <el-button size="small" type="primary" @click="handleEdit(row)">编辑</el-button>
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
const supervisions = ref([])

const fetchSupervisions = async () => {
  loading.value = true
  try {
    const res = await api.get('/selection/supervisions')
    supervisions.value = res
  } catch (error) {
    console.error('获取指导关系失败:', error)
  } finally {
    loading.value = false
  }
}

const handleView = (row) => {
  ElMessage.info('查看详情')
}

const handleEdit = (row) => {
  ElMessage.info('编辑指导关系')
}

onMounted(() => {
  fetchSupervisions()
})
</script>

<style scoped lang="scss">
.card-header {
  font-weight: 600;
}
</style>
