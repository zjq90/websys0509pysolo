<template>
  <div class="departments-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>院系列表</span>
          <el-button type="primary" @click="showAddDialog = true">
            <el-icon><Plus /></el-icon> 添加院系
          </el-button>
        </div>
      </template>
      
      <el-table :data="departments" style="width: 100%" v-loading="loading">
        <el-table-column prop="code" label="院系代码" width="120" />
        <el-table-column prop="name" label="院系名称" width="200" />
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="editDepartment(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteDepartment(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加院系" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="院系代码" prop="code">
          <el-input v-model="formData.code" />
        </el-form-item>
        <el-form-item label="院系名称" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="formData.description" type="textarea" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveDepartment">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const loading = ref(false)
const departments = ref([])
const showAddDialog = ref(false)

const formData = reactive({
  code: '',
  name: '',
  description: ''
})

const loadDepartments = async () => {
  loading.value = true
  try {
    departments.value = await request.get('/departments')
  } catch (error) {
    ElMessage.error('加载院系列表失败')
  } finally {
    loading.value = false
  }
}

const saveDepartment = async () => {
  try {
    await request.post('/departments', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadDepartments()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const editDepartment = (row) => {
  ElMessage.info('编辑功能开发中...')
}

const deleteDepartment = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该院系吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request.delete(`/departments/${row.id}`)
    ElMessage.success('删除成功')
    loadDepartments()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  loadDepartments()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
