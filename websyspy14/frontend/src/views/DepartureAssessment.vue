<template>
  <div>
    <el-card shadow="never" class="search-card">
      <el-row :gutter="16" align="middle">
        <el-col :span="6">
          <el-select v-model="searchCompletion" placeholder="完成状态" clearable style="width:100%">
            <el-option label="待进行" value="pending" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </el-col>
        <el-col :span="4">
          <el-button type="primary" @click="loadData">查询</el-button>
          <el-button @click="searchCompletion = ''; loadData()">重置</el-button>
        </el-col>
        <el-col :span="14" style="text-align:right">
          <el-button type="primary" @click="openDialog()" v-if="isAdmin">
            <el-icon><Plus /></el-icon> 创建出站考核任务
          </el-button>
        </el-col>
      </el-row>
    </el-card>

    <el-card shadow="never" style="margin-top:16px">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" width="60" align="center" />
        <el-table-column prop="task_name" label="考核任务" min-width="180" show-overflow-tooltip />
        <el-table-column prop="assessment_date" label="考核日期" width="110" align="center" />
        <el-table-column prop="location" label="考核地点" width="140" show-overflow-tooltip />
        <el-table-column prop="participant_count" label="参与人数" width="90" align="center" />
        <el-table-column prop="assessment_type" label="考核类型" width="120" align="center" />
        <el-table-column prop="target_type" label="考核对象" width="140" align="center" />
        <el-table-column label="完成状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="completionType(row.completion_status)" size="small">{{ completionLabel(row.completion_status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" align="center" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button link type="warning" size="small" @click="openDialog(row)" v-if="isAdmin">编辑</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)" v-if="isAdmin">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px" destroy-on-close>
      <el-form :model="form" :rules="formRules" ref="formRef" label-width="100px">
        <el-form-item label="任务名称" prop="task_name">
          <el-input v-model="form.task_name" placeholder="请输入考核任务名称" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="考核日期">
              <el-input v-model="form.assessment_date" placeholder="如 2026-06-20" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="考核地点">
              <el-input v-model="form.location" placeholder="请输入考核地点" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="考核类型">
              <el-select v-model="form.assessment_type" style="width:100%">
                <el-option label="出站考核" value="出站考核" />
                <el-option label="延期出站考核" value="延期出站考核" />
                <el-option label="专项考核" value="专项考核" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="考核对象">
              <el-select v-model="form.target_type" style="width:100%">
                <el-option label="已申请出站博士后" value="已申请出站博士后" />
                <el-option label="延期出站" value="延期出站" />
                <el-option label="出站审核通过" value="出站审核通过" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="参与人数">
          <el-input-number v-model="form.participant_count" :min="1" :max="50" />
        </el-form-item>
        <el-form-item label="完成状态">
          <el-select v-model="form.completion_status" style="width:100%">
            <el-option label="待进行" value="pending" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </el-form-item>
        <el-form-item label="考核对象选择">
          <el-select v-model="form.member_ids" multiple placeholder="请选择博士后" style="width:100%">
            <el-option v-for="p in postdocs" :key="p.id" :label="p.name + ' (' + p.department + ')'" :value="p.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="2" placeholder="请输入考核说明" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="出站考核详情" width="700px" destroy-on-close>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="考核任务">{{ currentRow.task_name }}</el-descriptions-item>
        <el-descriptions-item label="考核日期">{{ currentRow.assessment_date }}</el-descriptions-item>
        <el-descriptions-item label="考核地点">{{ currentRow.location }}</el-descriptions-item>
        <el-descriptions-item label="参与人数">{{ currentRow.participant_count }}</el-descriptions-item>
        <el-descriptions-item label="考核类型">{{ currentRow.assessment_type }}</el-descriptions-item>
        <el-descriptions-item label="考核对象">{{ currentRow.target_type }}</el-descriptions-item>
        <el-descriptions-item label="完成状态">
          <el-tag :type="completionType(currentRow.completion_status)">{{ completionLabel(currentRow.completion_status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="描述" :span="2">{{ currentRow.description }}</el-descriptions-item>
      </el-descriptions>
      <el-divider content-position="left">考核对象列表</el-divider>
      <el-table :data="currentRow.members || []" stripe border size="small">
        <el-table-column prop="user_name" label="姓名" />
        <el-table-column prop="target_status" label="对象状态" />
      </el-table>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getDepartureAssessments, createDepartureAssessment, updateDepartureAssessment, deleteDepartureAssessment } from '../api/departureAssessment'
import { getUsers } from '../api/auth'

const user = JSON.parse(localStorage.getItem('user') || '{}')
const isAdmin = computed(() => user.role === 'admin')

const searchCompletion = ref('')
const tableData = ref([])
const dialogVisible = ref(false)
const detailVisible = ref(false)
const dialogTitle = ref('创建出站考核任务')
const editingId = ref(null)
const currentRow = ref({})
const formRef = ref()
const postdocs = ref([])

const form = reactive({
  task_name: '', assessment_date: '', location: '', participant_count: 1,
  completion_status: 'pending', assessment_type: '出站考核', target_type: '已申请出站博士后',
  member_ids: [], description: ''
})
const formRules = { task_name: [{ required: true, message: '请输入任务名称', trigger: 'blur' }] }

const completionType = (s) => ({ pending: 'info', in_progress: 'warning', completed: 'success' }[s] || 'info')
const completionLabel = (s) => ({ pending: '待进行', in_progress: '进行中', completed: '已完成' }[s] || s)

const loadData = async () => {
  const params = {}
  if (searchCompletion.value) params.completion_status = searchCompletion.value
  tableData.value = await getDepartureAssessments(params)
}

const loadPostdocs = async () => {
  postdocs.value = await getUsers({ role: 'postdoc' })
}

const openDialog = (row) => {
  if (row) {
    dialogTitle.value = '编辑出站考核'
    editingId.value = row.id
    Object.assign(form, {
      task_name: row.task_name, assessment_date: row.assessment_date, location: row.location,
      participant_count: row.participant_count, completion_status: row.completion_status,
      assessment_type: row.assessment_type, target_type: row.target_type,
      member_ids: (row.members || []).map(m => m.user_id), description: row.description
    })
  } else {
    dialogTitle.value = '创建出站考核任务'
    editingId.value = null
    Object.assign(form, {
      task_name: '', assessment_date: '', location: '', participant_count: 1,
      completion_status: 'pending', assessment_type: '出站考核', target_type: '已申请出站博士后',
      member_ids: [], description: ''
    })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  await formRef.value.validate()
  const data = { ...form, created_by: user.id }
  if (editingId.value) {
    await updateDepartureAssessment(editingId.value, data)
    ElMessage.success('更新成功')
  } else {
    await createDepartureAssessment(data)
    ElMessage.success('创建成功')
  }
  dialogVisible.value = false
  loadData()
}

const viewDetail = (row) => { currentRow.value = row; detailVisible.value = true }

const handleDelete = async (row) => {
  await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
  await deleteDepartureAssessment(row.id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(() => { loadData(); loadPostdocs() })
</script>

<style scoped>
.search-card :deep(.el-card__body) { padding: 16px 20px; }
</style>
