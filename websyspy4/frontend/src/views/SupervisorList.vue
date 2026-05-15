<template>
  <div class="supervisor-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>导师列表</span>
          <el-button v-if="userRole === 'admin'" type="primary" @click="handleAdd">
            <el-icon><Plus /></el-icon>
            新增导师
          </el-button>
        </div>
      </template>
      
      <el-table :data="supervisors" v-loading="loading" border>
        <el-table-column prop="employee_id" label="工号" width="120" />
        <el-table-column prop="user.real_name" label="姓名" width="120">
          <template #default="{ row }">{{ row.user?.real_name }}</template>
        </el-table-column>
        <el-table-column prop="department.name" label="院系" width="150">
          <template #default="{ row }">{{ row.department?.name }}</template>
        </el-table-column>
        <el-table-column prop="title" label="职称" width="100" />
        <el-table-column prop="research_direction" label="研究方向" />
        <el-table-column prop="max_students" label="最大带生数" width="120" />
        <el-table-column prop="is_selected" label="可选状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_selected ? 'success' : 'info'">
              {{ row.is_selected ? '可选' : '不可选' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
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
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '@/stores/user'
import api from '@/utils/request'

const router = useRouter()
const userStore = useUserStore()
const userRole = computed(() => userStore.userRole)

const loading = ref(false)
const supervisors = ref([])

const fetchSupervisors = async () => {
  loading.value = true
  try {
    const res = await api.get('/supervisors')
    supervisors.value = res
  } catch (error) {
    console.error('获取导师列表失败:', error)
  } finally {
    loading.value = false
  }
}

const handleAdd = () => {
  ElMessage.info('新增导师功能')
}

const handleView = (row) => {
  ElMessage.info(`查看导师: ${row.user?.real_name}`)
}

const handleEdit = (row) => {
  ElMessage.info(`编辑导师: ${row.user?.real_name}`)
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除导师 ${row.user?.real_name} 吗？`, '提示', {
      type: 'warning'
    })
    await api.delete(`/supervisors/${row.id}`)
    ElMessage.success('删除成功')
    fetchSupervisors()
  } catch {
  }
}

onMounted(() => {
  fetchSupervisors()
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
