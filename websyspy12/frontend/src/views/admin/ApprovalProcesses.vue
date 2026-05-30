<template>
  <div class="page-container">
    <div class="page-header">
      <h2>审批流程管理</h2>
      <el-button type="primary" @click="openDialog()">新建流程</el-button>
    </div>

    <el-card>
      <el-table :data="processes" stripe border>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="流程名称" />
        <el-table-column label="审批阶段">
          <template #default="{ row }">
            <div class="stages-list">
              <el-tag v-for="(stage, index) in row.stages" :key="index" style="margin-right: 5px; margin-bottom: 5px;">
                {{ index + 1 }}. {{ stage.name }}
              </el-tag>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'info'">
              {{ row.is_active ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="openDialog(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="deleteProcess(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑流程' : '新建流程'" width="600px">
      <el-form :model="form" label-width="100px">
        <el-form-item label="流程名称">
          <el-input v-model="form.name" placeholder="请输入流程名称" />
        </el-form-item>
        <el-form-item label="审批阶段">
          <div class="stages-editor">
            <div v-for="(stage, index) in form.stages" :key="index" class="stage-item">
              <span class="stage-index">{{ index + 1 }}.</span>
              <el-input v-model="stage.name" placeholder="阶段名称" style="width: 200px; margin-right: 10px;" />
              <el-input v-model="stage.description" placeholder="阶段说明" style="width: 200px; margin-right: 10px;" />
              <el-button type="danger" size="small" @click="removeStage(index)" :disabled="form.stages.length <= 1">
                删除
              </el-button>
            </div>
            <el-button type="primary" size="small" @click="addStage" style="margin-top: 10px;">
              + 添加阶段
            </el-button>
          </div>
        </el-form-item>
        <el-form-item label="启用状态">
          <el-switch v-model="form.is_active" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveProcess">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/api'

const processes = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const form = ref({
  id: null,
  name: '',
  stages: [{ name: '', description: '' }],
  is_active: true
})

const loadProcesses = async () => {
  try {
    const res = await adminApi.getApprovalProcesses()
    processes.value = res.data || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const openDialog = (row = null) => {
  if (row) {
    isEdit.value = true
    form.value = { ...row }
  } else {
    isEdit.value = false
    form.value = {
      id: null,
      name: '',
      stages: [{ name: '', description: '' }],
      is_active: true
    }
  }
  dialogVisible.value = true
}

const addStage = () => {
  form.value.stages.push({ name: '', description: '' })
}

const removeStage = (index) => {
  form.value.stages.splice(index, 1)
}

const saveProcess = async () => {
  try {
    if (isEdit.value) {
      await adminApi.updateApprovalProcess(form.value.id, form.value)
      ElMessage.success('更新成功')
    } else {
      await adminApi.createApprovalProcess(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadProcesses()
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

const deleteProcess = async (row) => {
  try {
    await ElMessageBox.confirm('确认删除该审批流程？', '提示', { type: 'warning' })
    await adminApi.deleteApprovalProcess(row.id)
    ElMessage.success('删除成功')
    loadProcesses()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  loadProcesses()
})
</script>

<style scoped>
.stages-editor {
  width: 100%;
}

.stage-item {
  display: flex;
  align-items: center;
  margin-bottom: 10px;
}

.stage-index {
  width: 30px;
  font-weight: bold;
}

.stages-list {
  max-width: 400px;
}
</style>
