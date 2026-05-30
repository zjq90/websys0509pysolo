<template>
  <div>
    <el-card shadow="never" class="search-card">
      <el-row :gutter="16" align="middle">
        <el-col :span="6">
          <el-select v-model="searchStatus" placeholder="审批状态" clearable style="width:100%">
            <el-option label="待审批" value="pending" />
            <el-option label="已通过" value="approved" />
            <el-option label="已拒绝" value="rejected" />
          </el-select>
        </el-col>
        <el-col :span="4">
          <el-button type="primary" @click="loadData">查询</el-button>
          <el-button @click="searchStatus = ''; loadData()">重置</el-button>
        </el-col>
        <el-col :span="14" style="text-align:right">
          <el-button type="primary" @click="openDialog()" v-if="isPostdoc">
            <el-icon><Plus /></el-icon> 新增开题申请
          </el-button>
        </el-col>
      </el-row>
    </el-card>

    <el-card shadow="never" style="margin-top:16px">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" width="60" align="center" />
        <el-table-column prop="user_name" label="申请人" width="90" align="center" />
        <el-table-column prop="title" label="开题题目" min-width="200" show-overflow-tooltip />
        <el-table-column prop="research_field" label="研究领域" width="120" align="center" />
        <el-table-column prop="expert_name" label="评审专家" width="90" align="center" />
        <el-table-column label="审批状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="review_result" label="审核结果" width="140" show-overflow-tooltip />
        <el-table-column prop="created_at" label="申请时间" width="170" align="center">
          <template #default="{ row }">{{ formatDate(row.created_at) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="200" align="center" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button link type="warning" size="small" @click="openDialog(row)" v-if="isPostdoc && row.user_id === userId && row.status === 'pending'">编辑</el-button>
            <el-button link type="success" size="small" @click="openReview(row)" v-if="isAdmin && row.status === 'pending'">审批</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)" v-if="isAdmin || (isPostdoc && row.user_id === userId)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px" destroy-on-close>
      <el-form :model="form" :rules="formRules" ref="formRef" label-width="100px">
        <el-form-item label="开题题目" prop="title">
          <el-input v-model="form.title" placeholder="请输入开题题目" />
        </el-form-item>
        <el-form-item label="研究领域" prop="research_field">
          <el-input v-model="form.research_field" placeholder="请输入研究领域" />
        </el-form-item>
        <el-form-item label="研究内容">
          <el-input v-model="form.research_content" type="textarea" :rows="3" placeholder="请输入研究内容" />
        </el-form-item>
        <el-form-item label="预期成果">
          <el-input v-model="form.expected_outcome" type="textarea" :rows="2" placeholder="请输入预期成果" />
        </el-form-item>
        <el-form-item label="开题资料">
          <el-input v-model="form.materials" placeholder="请输入开题资料，多个用逗号分隔" />
        </el-form-item>
        <el-divider content-position="left">专家信息</el-divider>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="专家姓名">
              <el-input v-model="form.expert_name" placeholder="请输入专家姓名" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="专家职称">
              <el-input v-model="form.expert_title" placeholder="请输入专家职称" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="所在单位">
              <el-input v-model="form.expert_unit" placeholder="请输入所在单位" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联系方式">
              <el-input v-model="form.expert_contact" placeholder="请输入联系方式" />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="reviewVisible" title="审批开题申请" width="500px" destroy-on-close>
      <el-form :model="reviewForm" label-width="100px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="reviewForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审核结果">
          <el-input v-model="reviewForm.review_result" placeholder="请输入审核结果" />
        </el-form-item>
        <el-form-item label="专家意见">
          <el-input v-model="reviewForm.review_comment" type="textarea" :rows="3" placeholder="请输入专家意见" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reviewVisible = false">取消</el-button>
        <el-button type="primary" @click="handleReview">提交审批</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="开题申请详情" width="650px" destroy-on-close>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="申请人">{{ currentRow.user_name }}</el-descriptions-item>
        <el-descriptions-item label="开题题目">{{ currentRow.title }}</el-descriptions-item>
        <el-descriptions-item label="研究领域">{{ currentRow.research_field }}</el-descriptions-item>
        <el-descriptions-item label="审批状态">
          <el-tag :type="statusType(currentRow.status)">{{ statusLabel(currentRow.status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="研究内容" :span="2">{{ currentRow.research_content }}</el-descriptions-item>
        <el-descriptions-item label="预期成果" :span="2">{{ currentRow.expected_outcome }}</el-descriptions-item>
        <el-descriptions-item label="开题资料" :span="2">{{ currentRow.materials }}</el-descriptions-item>
        <el-descriptions-item label="评审专家">{{ currentRow.expert_name }}</el-descriptions-item>
        <el-descriptions-item label="专家职称">{{ currentRow.expert_title }}</el-descriptions-item>
        <el-descriptions-item label="所在单位">{{ currentRow.expert_unit }}</el-descriptions-item>
        <el-descriptions-item label="联系方式">{{ currentRow.expert_contact }}</el-descriptions-item>
        <el-descriptions-item label="审核结果" :span="2">{{ currentRow.review_result || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="专家意见" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="审批人">{{ currentRow.reviewer || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="审批时间">{{ formatDate(currentRow.review_time) }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getTopicProposals, createTopicProposal, updateTopicProposal, reviewTopicProposal, deleteTopicProposal } from '../api/topicProposal'

const user = JSON.parse(localStorage.getItem('user') || '{}')
const userId = computed(() => user.id)
const isAdmin = computed(() => user.role === 'admin')
const isPostdoc = computed(() => user.role === 'postdoc')

const searchStatus = ref('')
const tableData = ref([])
const dialogVisible = ref(false)
const reviewVisible = ref(false)
const detailVisible = ref(false)
const dialogTitle = ref('新增开题申请')
const editingId = ref(null)
const currentRow = ref({})
const formRef = ref()

const form = reactive({
  title: '', research_field: '', research_content: '', expected_outcome: '',
  materials: '', expert_name: '', expert_title: '', expert_unit: '', expert_contact: ''
})

const formRules = {
  title: [{ required: true, message: '请输入开题题目', trigger: 'blur' }]
}

const reviewForm = reactive({ status: 'approved', review_result: '', review_comment: '' })

const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[s] || 'info')
const statusLabel = (s) => ({ pending: '待审批', approved: '已通过', rejected: '已拒绝' }[s] || s)
const formatDate = (d) => d ? new Date(d).toLocaleString('zh-CN') : ''

const loadData = async () => {
  const params = {}
  if (searchStatus.value) params.status = searchStatus.value
  if (isPostdoc.value) params.user_id = userId.value
  tableData.value = await getTopicProposals(params)
}

const openDialog = (row) => {
  if (row) {
    dialogTitle.value = '编辑开题申请'
    editingId.value = row.id
    Object.assign(form, { title: row.title, research_field: row.research_field, research_content: row.research_content, expected_outcome: row.expected_outcome, materials: row.materials, expert_name: row.expert_name, expert_title: row.expert_title, expert_unit: row.expert_unit, expert_contact: row.expert_contact })
  } else {
    dialogTitle.value = '新增开题申请'
    editingId.value = null
    Object.assign(form, { title: '', research_field: '', research_content: '', expected_outcome: '', materials: '', expert_name: '', expert_title: '', expert_unit: '', expert_contact: '' })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  await formRef.value.validate()
  if (editingId.value) {
    await updateTopicProposal(editingId.value, form)
    ElMessage.success('更新成功')
  } else {
    await createTopicProposal(form, userId.value)
    ElMessage.success('创建成功')
  }
  dialogVisible.value = false
  loadData()
}

const openReview = (row) => {
  currentRow.value = row
  Object.assign(reviewForm, { status: 'approved', review_result: '', review_comment: '' })
  reviewVisible.value = true
}

const handleReview = async () => {
  await reviewTopicProposal(currentRow.value.id, reviewForm, user.name)
  ElMessage.success('审批成功')
  reviewVisible.value = false
  loadData()
}

const viewDetail = (row) => {
  currentRow.value = row
  detailVisible.value = true
}

const handleDelete = async (row) => {
  await ElMessageBox.confirm('确认删除该开题申请？', '提示', { type: 'warning' })
  await deleteTopicProposal(row.id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(loadData)
</script>

<style scoped>
.search-card :deep(.el-card__body) {
  padding: 16px 20px;
}
</style>
