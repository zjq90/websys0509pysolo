<template>
  <div class="student-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学生列表</span>
          <el-button v-if="userRole === 'admin'" type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增学生
          </el-button>
        </div>
      </template>
      
      <el-table :data="students" v-loading="loading" border>
        <el-table-column prop="student_id" label="学号" width="120" />
        <el-table-column prop="user.real_name" label="姓名" width="120">
          <template #default="{ row }">{{ row.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="department.name" label="院系" width="150">
          <template #default="{ row }">{{ row.department?.name }}</template>
        </el-table-column>
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="research_interest" label="研究兴趣" />
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看</el-button>
            <el-button size="small" type="primary" @click="handleEdit(row)">编辑</el-button>
            <el-button v-if="userRole === 'admin'" size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '@/stores/user'
import api from '@/utils/request'

const userStore = useUserStore()
const userRole = computed(() => userStore.userRole)

const loading = ref(false)
const students = ref([])

const fetchStudents = async () => {
  loading.value = true
  try {
    const res = await api.get('/students')
    students.value = res
  } catch (error) {
    console.error('获取学生列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleAdd = () => {
  ElMessage.info('新增学生功能')
}

const handleView = (row) => {
  ElMessage.info(`查看学生: ${row.user?.real_name}`)
}

const handleEdit = (row) => {
  ElMessage.info(`编辑学生: ${row.user?.real_name}`)
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除学生 ${row.user?.real_name} 吗？`, '提示', {
      type: 'warning'
    })
    await api.delete(`/students/${row.id}`)
    ElMessage.success('删除成功')
    fetchStudents()
  } catch {
  }
}

onMounted(() => {
  fetchStudents()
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
