<template>
  <div>
    <el-card shadow="never" class="search-card">
      <el-row :gutter="16" align="middle">
        <el-col :span="5">
          <el-select v-model="searchStatus" placeholder="报告会状态" clearable style="width:100%">
            <el-option label="未完成" value="not_started" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </el-col>
        <el-col :span="5">
          <el-select v-model="searchApproval" placeholder="审批状态" clearable style="width:100%">
            <el-option label="待审批" value="pending" />
            <el-option label="已通过" value="approved" />
            <el-option label="已拒绝" value="rejected" />
          </el-select>
        </el-col>
        <el-col :span="4">
          <el-button type="primary" @click="loadData">查询</el-button>
          <el-button @click="searchStatus = ''; searchApproval = ''; loadData()">重置</el-button>
        </el-col>
        <el-col :span="10" style="text-align:right">
          <el-button type="info" @click="loadSummary" v-if="isPostdoc">
            <el-icon><DataLine /></el-icon> 我的汇总
          </el-button>
          <el-button type="primary" @click="openDialog()" v-if="isPostdoc">
            <el-icon><Plus /></el-icon> 新增学术报告会
          </el-button>
        </el-col>
      </el-row>
    </el-card>

    <el-row :gutter="16" v-if="summaryVisible" style="margin-top:16px">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num" style="color:#409eff">{{ summary.total }}</div>
          <div class="stat-label">总计</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num" style="color:#e6a23c">{{ summary.not_started }}</div>
          <div class="stat-label">未完成</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num" style="color:#67c23a">{{ summary.in_progress }}</div>
          <div class="stat-label">进行中</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-num" style="color:#909399">{{ summary.completed }}</div>
          <div class="stat-label">已完成</div>
        </el-card>
      </el-col>
    </el-row>

    <el-card shadow="never" style="margin-top:16px">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" width="60" align="center" />
        <el-table-column prop="user_name" label="申请人" width="90" align="center" />
        <el-table-column prop="title" label="报告会名称" min-width="180" show-overflow-tooltip />
        <el-table-column prop="speaker" label="报告人" width="90" align="center" />
        <el-table-column prop="seminar_date" label="日期" width="110" align="center" />
        <el-table-column prop="location" label="地点" width="130" show-overflow-tooltip />
        <el-table-column label="状态" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="seminarStatusType(row.status)" size="small">{{ seminarStatusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="审批" width="90" align="center">
          <template #default="{ row }">
            <el-tag :type="approvalStatusType(row.approval_status)" size="small">{{ approvalStatusLabel(row.approval_status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" align="center" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button link type="warning" size="small" @click="openDialog(row)" v-if="isPostdoc && row.user_id === userId">编辑</el-button>
            <el-button link type="success" size="small" @click="openReview(row)" v-if="isAdmin && row.approval_status === 'pending'">审批</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px" destroy-on-close>
      <el-form :model="form" :rules="formRules" ref="formRef" label-width="100px">
        <el-form-item label="报告会名称" prop="title">
          <el-input v-model="form.title" placeholder="请输入报告会名称" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="报告人">
              <el-input v-model="form.speaker" placeholder="请输入报告人" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="报告人单位">
              <el-input v-model="form.speaker_unit" placeholder="请输入报告人单位" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="报告日期">
              <el-input v-model="form.seminar_date" placeholder="如 2026-06-01" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="报告地点">
              <el-input v-model="form.location" placeholder="请输入报告地点" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="报告内容">
          <el-input v-model="form.content" type="textarea" :rows="3" placeholder="请输入报告会内容" />
        </el-form-item>
        <el-form-item label="状态" v-if="editingId">
          <el-select v-model="form.status" style="width:100%">
            <el-option label="未完成" value="not_started" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="reviewVisible" title="审批学术报告会" width="500px" destroy-on-close>
      <el-form :model="reviewForm" label-width="100px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="reviewForm.approval_status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input v-model="reviewForm.review_comment" type="textarea" :rows="3" placeholder="请输入审批意见" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reviewVisible = false">取消</el-button>
        <el-button type="primary" @click="handleReview">提交审批</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="学术报告会详情" width="600px" destroy-on-close>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="申请人">{{ currentRow.user_name }}</el-descriptions-item>
        <el-descriptions-item label="报告会名称">{{ currentRow.title }}</el-descriptions-item>
        <el-descriptions-item label="报告人">{{ currentRow.speaker }}</el-descriptions-item>
        <el-descriptions-item label="报告人单位">{{ currentRow.speaker_unit }}</el-descriptions-item>
        <el-descriptions-item label="报告日期">{{ currentRow.seminar_date }}</el-descriptions-item>
        <el-descriptions-item label="报告地点">{{ currentRow.location }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="seminarStatusType(currentRow.status)">{{ seminarStatusLabel(currentRow.status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="审批状态">
          <el-tag :type="approvalStatusType(currentRow.approval_status)">{{ approvalStatusLabel(currentRow.approval_status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="报告内容" :span="2">{{ currentRow.content }}</el-descriptions-item>
        <el-descriptions-item label="审批意见" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAcademicSeminars, createAcademicSeminar, updateAcademicSeminar, reviewAcademicSeminar, deleteAcademicSeminar, getSeminarSummary } from '../api/academicSeminar'

const user = JSON.parse(localStorage.getItem('user') || '{}')
const userId = computed(() => user.id)
const isAdmin = computed(() => user.role === 'admin')
const isPostdoc = computed(() => user.role === 'postdoc')

const searchStatus = ref('')
const searchApproval = ref('')
const tableData = ref([])
const dialogVisible = ref(false)
const reviewVisible = ref(false)
const detailVisible = ref(false)
const summaryVisible = ref(false)
const dialogTitle = ref('新增学术报告会')
const editingId = ref(null)
const currentRow = ref({})
const formRef = ref()

const summary = reactive({ total: 0, not_started: 0, in_progress: 0, completed: 0 })

const form = reactive({
  title: '', speaker: '', speaker_unit: '', seminar_date: '', location: '', content: '', status: 'not_started'
})
const formRules = { title: [{ required: true, message: '请输入报告会名称', trigger: 'blur' }] }
const reviewForm = reactive({ approval_status: 'approved', review_comment: '' })

const seminarStatusType = (s) => ({ not_started: 'info', in_progress: 'warning', completed: 'success' }[s] || 'info')
const seminarStatusLabel = (s) => ({ not_started: '未完成', in_progress: '进行中', completed: '已完成' }[s] || s)
const approvalStatusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[s] || 'info')
const approvalStatusLabel = (s) => ({ pending: '待审批', approved: '已通过', rejected: '已拒绝' }[s] || s)

const loadData = async () => {
  const params = {}
  if (searchStatus.value) params.status = searchStatus.value
  if (searchApproval.value) params.approval_status = searchApproval.value
  if (isPostdoc.value) params.user_id = userId.value
  tableData.value = await getAcademicSeminars(params)
}

const loadSummary = async () => {
  const res = await getSeminarSummary(userId.value)
  Object.assign(summary, res)
  summaryVisible.value = true
}

const openDialog = (row) => {
  if (row) {
    dialogTitle.value = '编辑学术报告会'
    editingId.value = row.id
    Object.assign(form, { title: row.title, speaker: row.speaker, speaker_unit: row.speaker_unit, seminar_date: row.seminar_date, location: row.location, content: row.content, status: row.status })
  } else {
    dialogTitle.value = '新增学术报告会'
    editingId.value = null
    Object.assign(form, { title: '', speaker: '', speaker_unit: '', seminar_date: '', location: '', content: '', status: 'not_started' })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  await formRef.value.validate()
  if (editingId.value) {
    await updateAcademicSeminar(editingId.value, form)
    ElMessage.success('更新成功')
  } else {
    await createAcademicSeminar(form, userId.value)
    ElMessage.success('创建成功')
  }
  dialogVisible.value = false
  loadData()
}

const openReview = (row) => {
  currentRow.value = row
  Object.assign(reviewForm, { approval_status: 'approved', review_comment: '' })
  reviewVisible.value = true
}

const handleReview = async () => {
  await reviewAcademicSeminar(currentRow.value.id, reviewForm, user.name)
  ElMessage.success('审批成功')
  reviewVisible.value = false
  loadData()
}

const viewDetail = (row) => {
  currentRow.value = row
  detailVisible.value = true
}

const handleDelete = async (row) => {
  await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
  await deleteAcademicSeminar(row.id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(loadData)
</script>

<style scoped>
.search-card :deep(.el-card__body) { padding: 16px 20px; }
.stat-card { text-align: center; padding: 10px 0; }
.stat-num { font-size: 32px; font-weight: 700; }
.stat-label { font-size: 14px; color: #909399; margin-top: 4px; }
</style>
