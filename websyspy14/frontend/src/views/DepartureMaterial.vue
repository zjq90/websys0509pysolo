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
            <el-icon><Plus /></el-icon> 提交出站资料
          </el-button>
        </el-col>
      </el-row>
    </el-card>

    <el-card shadow="never" style="margin-top:16px">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" width="60" align="center" />
        <el-table-column prop="user_name" label="博士后" width="90" align="center" />
        <el-table-column prop="research_achievements" label="科研成果" min-width="200" show-overflow-tooltip />
        <el-table-column prop="papers" label="论文" min-width="180" show-overflow-tooltip />
        <el-table-column label="审批状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="考核结果" width="100" align="center">
          <template #default="{ row }">
            <el-tag v-if="row.result_level" :type="levelType(row.result_level)" size="small">{{ row.result_level }}</el-tag>
            <span v-else style="color:#c0c4cc">暂无</span>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" align="center" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button link type="warning" size="small" @click="openDialog(row)" v-if="isPostdoc && row.user_id === userId && row.status === 'pending'">编辑</el-button>
            <el-button link type="success" size="small" @click="openReview(row)" v-if="isAdmin && row.status === 'pending'">审批</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px" destroy-on-close>
      <el-form :model="form" ref="formRef" label-width="100px">
        <el-form-item label="科研成果">
          <el-input v-model="form.research_achievements" type="textarea" :rows="3" placeholder="请描述科研成果（论文、专利、获奖等）" />
        </el-form-item>
        <el-form-item label="论文">
          <el-input v-model="form.papers" type="textarea" :rows="3" placeholder="请列出发表的论文" />
        </el-form-item>
        <el-form-item label="研究工作报告">
          <el-input v-model="form.research_report" type="textarea" :rows="4" placeholder="请填写研究工作书面报告" />
        </el-form-item>
        <el-form-item label="其他材料">
          <el-input v-model="form.other_materials" placeholder="请输入其他材料，多个用逗号分隔" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="reviewVisible" title="审批出站资料" width="500px" destroy-on-close>
      <el-form :model="reviewForm" label-width="100px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="reviewForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="考核结果级别">
          <el-select v-model="reviewForm.result_level" placeholder="请选择" style="width:100%">
            <el-option label="优秀" value="优秀" />
            <el-option label="良好" value="良好" />
            <el-option label="合格" value="合格" />
            <el-option label="不合格" value="不合格" />
          </el-select>
        </el-form-item>
        <el-form-item label="审核结果">
          <el-input v-model="reviewForm.review_result" placeholder="请输入审核结果" />
        </el-form-item>
        <el-form-item label="考核评语">
          <el-input v-model="reviewForm.review_comment" type="textarea" :rows="3" placeholder="请输入考核评语" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reviewVisible = false">取消</el-button>
        <el-button type="primary" @click="handleReview">提交审批</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="出站资料详情" width="700px" destroy-on-close>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="博士后">{{ currentRow.user_name }}</el-descriptions-item>
        <el-descriptions-item label="审批状态">
          <el-tag :type="statusType(currentRow.status)">{{ statusLabel(currentRow.status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="考核结果">
          <el-tag v-if="currentRow.result_level" :type="levelType(currentRow.result_level)">{{ currentRow.result_level }}</el-tag>
          <span v-else>暂无</span>
        </el-descriptions-item>
        <el-descriptions-item label="审批人">{{ currentRow.reviewer || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="科研成果" :span="2">{{ currentRow.research_achievements }}</el-descriptions-item>
        <el-descriptions-item label="论文" :span="2">
          <div style="white-space:pre-line">{{ currentRow.papers }}</div>
        </el-descriptions-item>
        <el-descriptions-item label="研究工作报告" :span="2">{{ currentRow.research_report }}</el-descriptions-item>
        <el-descriptions-item label="其他材料" :span="2">{{ currentRow.other_materials }}</el-descriptions-item>
        <el-descriptions-item label="审核结果" :span="2">{{ currentRow.review_result || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="考核评语" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getDepartureMaterials, createDepartureMaterial, updateDepartureMaterial, reviewDepartureMaterial, deleteDepartureMaterial } from '../api/departureMaterial'

const user = JSON.parse(localStorage.getItem('user') || '{}')
const userId = computed(() => user.id)
const isAdmin = computed(() => user.role === 'admin')
const isPostdoc = computed(() => user.role === 'postdoc')

const searchStatus = ref('')
const tableData = ref([])
const dialogVisible = ref(false)
const reviewVisible = ref(false)
const detailVisible = ref(false)
const dialogTitle = ref('提交出站资料')
const editingId = ref(null)
const currentRow = ref({})
const formRef = ref()

const form = reactive({
  research_achievements: '', papers: '', research_report: '', other_materials: ''
})
const reviewForm = reactive({ status: 'approved', result_level: '', review_result: '', review_comment: '' })

const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[s] || 'info')
const statusLabel = (s) => ({ pending: '待审批', approved: '已通过', rejected: '已拒绝' }[s] || s)
const levelType = (l) => ({ '优秀': 'success', '良好': 'primary', '合格': 'warning', '不合格': 'danger' }[l] || 'info')

const loadData = async () => {
  const params = {}
  if (searchStatus.value) params.status = searchStatus.value
  if (isPostdoc.value) params.user_id = userId.value
  tableData.value = await getDepartureMaterials(params)
}

const openDialog = (row) => {
  if (row) {
    dialogTitle.value = '编辑出站资料'
    editingId.value = row.id
    Object.assign(form, { research_achievements: row.research_achievements, papers: row.papers, research_report: row.research_report, other_materials: row.other_materials })
  } else {
    dialogTitle.value = '提交出站资料'
    editingId.value = null
    Object.assign(form, { research_achievements: '', papers: '', research_report: '', other_materials: '' })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  if (editingId.value) {
    await updateDepartureMaterial(editingId.value, form)
    ElMessage.success('更新成功')
  } else {
    await createDepartureMaterial(form, userId.value)
    ElMessage.success('提交成功')
  }
  dialogVisible.value = false
  loadData()
}

const openReview = (row) => {
  currentRow.value = row
  Object.assign(reviewForm, { status: 'approved', result_level: '', review_result: '', review_comment: '' })
  reviewVisible.value = true
}

const handleReview = async () => {
  await reviewDepartureMaterial(currentRow.value.id, reviewForm, user.name)
  ElMessage.success('审批成功')
  reviewVisible.value = false
  loadData()
}

const viewDetail = (row) => { currentRow.value = row; detailVisible.value = true }

const handleDelete = async (row) => {
  await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
  await deleteDepartureMaterial(row.id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(loadData)
</script>

<style scoped>
.search-card :deep(.el-card__body) { padding: 16px 20px; }
</style>
