<template>
  <div class="warning-items-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>预警事项设置</span>
          <el-button type="primary" @click="showAddDialog = true">
            <el-icon><Plus /></el-icon>
            添加预警
          </el-button>
        </div>
      </template>

      <el-table :data="warningItems" style="width: 100%" v-loading="loading">
        <el-table-column prop="name" label="预警名称" width="180" />
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="category" label="分类" width="100">
          <template #default="{ row }">
            <el-tag :type="getCategoryType(row.category)">{{ row.category }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="message_template" label="消息模板" show-overflow-tooltip />
        <el-table-column prop="send_count_limit" label="发送次数" width="100" />
        <el-table-column prop="applicable_departments" label="适用院系" width="150" show-overflow-tooltip />
        <el-table-column prop="is_enabled" label="状态" width="100">
          <template #default="{ row }">
            <el-switch v-model="row.is_enabled" @change="toggleEnabled(row)" />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="warning" @click="triggerWarning(row)">触发预警</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog
      v-model="showAddDialog"
      :title="editingItem ? '编辑预警事项' : '添加预警事项'"
      width="700px"
    >
      <el-form ref="warningForm" :model="warningForm" label-width="120px">
        <el-form-item label="预警名称" prop="name">
          <el-input v-model="warningForm.name" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="warningForm.description" type="textarea" :rows="2" />
        </el-form-item>
        <el-form-item label="分类" prop="category">
          <el-select v-model="warningForm.category" placeholder="请选择">
            <el-option label="成绩" value="成绩" />
            <el-option label="进度" value="进度" />
            <el-option label="论文" value="论文" />
            <el-option label="考勤" value="考勤" />
          </el-select>
        </el-form-item>
        <el-form-item label="消息模板" prop="message_template">
          <el-input v-model="warningForm.message_template" type="textarea" :rows="3" placeholder="使用 {student_name} 表示学生姓名" />
        </el-form-item>
        <el-form-item label="发送次数限制" prop="send_count_limit">
          <el-input-number v-model="warningForm.send_count_limit" :min="1" :max="10" />
        </el-form-item>
        <el-form-item label="适用院系" prop="applicable_departments">
          <el-input v-model="warningForm.applicable_departments" placeholder="多个院系用逗号分隔" />
        </el-form-item>
        <el-form-item label="适用专业" prop="applicable_majors">
          <el-input v-model="warningForm.applicable_majors" placeholder="多个专业用逗号分隔" />
        </el-form-item>
        <el-form-item label="适用年级" prop="applicable_grades">
          <el-input v-model="warningForm.applicable_grades" placeholder="多个年级用逗号分隔" />
        </el-form-item>
        <el-form-item label="适用培养类型" prop="applicable_education_types">
          <el-input v-model="warningForm.applicable_education_types" placeholder="硕士,博士" />
        </el-form-item>
        <el-form-item label="是否启用">
          <el-switch v-model="warningForm.is_enabled" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveWarningItem">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const warningItems = ref([])
const loading = ref(false)
const showAddDialog = ref(false)
const editingItem = ref(null)

const warningForm = ref({
  name: '',
  description: '',
  category: '成绩',
  message_template: '',
  send_count_limit: 1,
  applicable_departments: '',
  applicable_majors: '',
  applicable_grades: '',
  applicable_education_types: '',
  is_enabled: true
})

const getCategoryType = (category) => {
  const types = {
    '成绩': 'danger',
    '进度': 'warning',
    '论文': 'info',
    '考勤': 'primary'
  }
  return types[category] || 'primary'
}

const loadWarningItems = async () => {
  loading.value = true
  try {
    warningItems.value = await request({
      url: '/warning/items',
      method: 'get'
    })
  } catch (error) {
    console.error('加载预警事项失败:', error)
  } finally {
    loading.value = false
  }
}

const toggleEnabled = async (row) => {
  try {
    await request({
      url: `/warning/items/${row.id}`,
      method: 'put',
      data: row
    })
    ElMessage.success('状态更新成功')
  } catch (error) {
    console.error('更新状态失败:', error)
    row.is_enabled = !row.is_enabled
  }
}

const handleEdit = (row) => {
  editingItem.value = row
  warningForm.value = { ...row }
  showAddDialog.value = true
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除预警事项"${row.name}"吗?`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request({
      url: `/warning/items/${row.id}`,
      method: 'delete'
    })
    ElMessage.success('删除成功')
    loadWarningItems()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
    }
  }
}

const triggerWarning = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要触发预警事项"${row.name}"吗?这将向所有符合条件的学生发送预警。`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request({
      url: `/warning/trigger/${row.id}`,
      method: 'post'
    })
    ElMessage.success('预警触发成功')
  } catch (error) {
    if (error !== 'cancel') {
      console.error('触发预警失败:', error)
    }
  }
}

const saveWarningItem = async () => {
  try {
    if (editingItem.value) {
      await request({
        url: `/warning/items/${editingItem.value.id}`,
        method: 'put',
        data: warningForm.value
      })
      ElMessage.success('更新成功')
    } else {
      await request({
        url: '/warning/items',
        method: 'post',
        data: warningForm.value
      })
      ElMessage.success('添加成功')
    }
    showAddDialog.value = false
    loadWarningItems()
  } catch (error) {
    console.error('保存失败:', error)
  }
}

onMounted(() => {
  loadWarningItems()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
