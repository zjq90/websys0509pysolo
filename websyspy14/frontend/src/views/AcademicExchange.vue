<template>
  <div>
    <el-card shadow="never" class="search-card">
      <el-row :gutter="16" align="middle">
        <el-col :span="5">
          <el-select v-model="searchType" placeholder="项目类型" clearable style="width:100%">
            <el-option label="国际会议" value="国际会议" />
            <el-option label="国内会议" value="国内会议" />
            <el-option label="学术访问" value="学术访问" />
            <el-option label="合作研究" value="合作研究" />
          </el-select>
        </el-col>
        <el-col :span="5">
          <el-select v-model="searchStatus" placeholder="审批状态" clearable style="width:100%">
            <el-option label="待审批" value="pending" />
            <el-option label="已通过" value="approved" />
            <el-option label="已拒绝" value="rejected" />
          </el-select>
        </el-col>
        <el-col :span="4">
          <el-button type="primary" @click="loadData">查询</el-button>
          <el-button @click="searchType = ''; searchStatus = ''; loadData()">重置</el-button>
        </el-col>
        <el-col :span="10" style="text-align:right">
          <el-button type="info" @click="loadStatistics" v-if="isAdmin">
            <el-icon><TrendCharts /></el-icon> 项目统计
          </el-button>
          <el-button type="primary" @click="openDialog()" v-if="isPostdoc">
            <el-icon><Plus /></el-icon> 新增交流项目
          </el-button>
        </el-col>
      </el-row>
    </el-card>

    <el-card shadow="never" v-if="statsVisible" style="margin-top:16px">
      <template #header><span style="font-weight:600">项目统计</span></template>
      <el-row :gutter="24">
        <el-col :span="6" class="stat-col">
          <div class="stat-item">
            <div class="stat-num" style="color:#409eff">{{ stats.total }}</div>
            <div class="stat-label">项目总数</div>
          </div>
        </el-col>
        <el-col :span="18">
          <el-row :gutter="16">
            <el-col :span="12">
              <div style="font-size:14px;font-weight:600;margin-bottom:8px">按类型统计</div>
              <div v-for="(count, type) in stats.by_type" :key="type" class="stat-row">
                <span>{{ type }}</span>
                <el-progress :percentage="Math.round(count/stats.total*100)" :stroke-width="16" :text-inside="true" style="flex:1;margin:0 12px" />
                <span>{{ count }}项</span>
              </div>
            </el-col>
            <el-col :span="12">
              <div style="font-size:14px;font-weight:600;margin-bottom:8px">按状态统计</div>
              <div v-for="(count, status) in stats.by_status" :key="status" class="stat-row">
                <span>{{ statusLabel(status) }}</span>
                <el-progress :percentage="Math.round(count/stats.total*100)" :stroke-width="16" :text-inside="true" :color="statusColor(status)" style="flex:1;margin:0 12px" />
                <span>{{ count }}项</span>
              </div>
            </el-col>
          </el-row>
        </el-col>
      </el-row>
    </el-card>

    <el-card shadow="never" style="margin-top:16px">
      <el-table :data="tableData" stripe border style="width:100%">
        <el-table-column prop="id" label="ID" width="60" align="center" />
        <el-table-column prop="user_name" label="申请人" width="90" align="center" />
        <el-table-column prop="project_name" label="项目名称" min-width="180" show-overflow-tooltip />
        <el-table-column prop="project_type" label="项目类型" width="100" align="center" />
        <el-table-column prop="destination" label="目的地" width="120" show-overflow-tooltip />
        <el-table-column prop="start_date" label="开始日期" width="110" align="center" />
        <el-table-column prop="end_date" label="结束日期" width="110" align="center" />
        <el-table-column prop="budget" label="预算(元)" width="100" align="center" />
        <el-table-column label="状态" width="100" align="center">
          <template #default="{ row }">
            <el-tag :type="statusType(row.status)" size="small">{{ statusLabel(row.status) }}</el-tag>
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

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="650px" destroy-on-close>
      <el-form :model="form" :rules="formRules" ref="formRef" label-width="100px">
        <el-form-item label="项目名称" prop="project_name">
          <el-input v-model="form.project_name" placeholder="请输入项目名称" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="项目类型">
              <el-select v-model="form.project_type" style="width:100%">
                <el-option label="国际会议" value="国际会议" />
                <el-option label="国内会议" value="国内会议" />
                <el-option label="学术访问" value="学术访问" />
                <el-option label="合作研究" value="合作研究" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="交流形式">
              <el-select v-model="form.exchange_form" style="width:100%">
                <el-option label="学术报告" value="学术报告" />
                <el-option label="学术访问" value="学术访问" />
                <el-option label="合作研究" value="合作研究" />
                <el-option label="培训进修" value="培训进修" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="目的地">
          <el-input v-model="form.destination" placeholder="请输入目的地" />
        </el-form-item>
        <el-row :gutter="16">
          <el-col :span="12">
            <el-form-item label="开始日期">
              <el-input v-model="form.start_date" placeholder="如 2026-06-01" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="结束日期">
              <el-input v-model="form.end_date" placeholder="如 2026-06-07" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item label="项目内容">
          <el-input v-model="form.content" type="textarea" :rows="3" placeholder="请输入项目内容" />
        </el-form-item>
        <el-form-item label="预算(元)">
          <el-input v-model="form.budget" placeholder="请输入预算金额" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="reviewVisible" title="审批学术交流项目" width="500px" destroy-on-close>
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
        <el-form-item label="审批意见">
          <el-input v-model="reviewForm.review_comment" type="textarea" :rows="3" placeholder="请输入审批意见" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reviewVisible = false">取消</el-button>
        <el-button type="primary" @click="handleReview">提交审批</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="学术交流项目详情" width="650px" destroy-on-close>
      <el-descriptions :column="2" border>
        <el-descriptions-item label="申请人">{{ currentRow.user_name }}</el-descriptions-item>
        <el-descriptions-item label="项目名称">{{ currentRow.project_name }}</el-descriptions-item>
        <el-descriptions-item label="项目类型">{{ currentRow.project_type }}</el-descriptions-item>
        <el-descriptions-item label="交流形式">{{ currentRow.exchange_form }}</el-descriptions-item>
        <el-descriptions-item label="目的地">{{ currentRow.destination }}</el-descriptions-item>
        <el-descriptions-item label="预算">{{ currentRow.budget }}元</el-descriptions-item>
        <el-descriptions-item label="开始日期">{{ currentRow.start_date }}</el-descriptions-item>
        <el-descriptions-item label="结束日期">{{ currentRow.end_date }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="statusType(currentRow.status)">{{ statusLabel(currentRow.status) }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="审核结果">{{ currentRow.review_result || '暂无' }}</el-descriptions-item>
        <el-descriptions-item label="项目内容" :span="2">{{ currentRow.content }}</el-descriptions-item>
        <el-descriptions-item label="审批意见" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAcademicExchanges, createAcademicExchange, updateAcademicExchange, reviewAcademicExchange, deleteAcademicExchange, getExchangeStatistics } from '../api/academicExchange'

const user = JSON.parse(localStorage.getItem('user') || '{}')
const userId = computed(() => user.id)
const isAdmin = computed(() => user.role === 'admin')
const isPostdoc = computed(() => user.role === 'postdoc')

const searchType = ref('')
const searchStatus = ref('')
const tableData = ref([])
const dialogVisible = ref(false)
const reviewVisible = ref(false)
const detailVisible = ref(false)
const statsVisible = ref(false)
const dialogTitle = ref('新增交流项目')
const editingId = ref(null)
const currentRow = ref({})
const formRef = ref()

const stats = reactive({ total: 0, by_type: {}, by_status: {} })

const form = reactive({
  project_name: '', project_type: '国际会议', exchange_form: '学术报告',
  destination: '', start_date: '', end_date: '', content: '', budget: ''
})
const formRules = { project_name: [{ required: true, message: '请输入项目名称', trigger: 'blur' }] }
const reviewForm = reactive({ status: 'approved', review_result: '', review_comment: '' })

const statusType = (s) => ({ pending: 'warning', approved: 'success', rejected: 'danger' }[s] || 'info')
const statusLabel = (s) => ({ pending: '待审批', approved: '已通过', rejected: '已拒绝' }[s] || s)
const statusColor = (s) => ({ pending: '#e6a23c', approved: '#67c23a', rejected: '#f56c6c' }[s] || '#409eff')

const loadData = async () => {
  const params = {}
  if (searchType.value) params.project_type = searchType.value
  if (searchStatus.value) params.status = searchStatus.value
  if (isPostdoc.value) params.user_id = userId.value
  tableData.value = await getAcademicExchanges(params)
}

const loadStatistics = async () => {
  const res = await getExchangeStatistics()
  Object.assign(stats, res)
  statsVisible.value = true
}

const openDialog = (row) => {
  if (row) {
    dialogTitle.value = '编辑交流项目'
    editingId.value = row.id
    Object.assign(form, { project_name: row.project_name, project_type: row.project_type, exchange_form: row.exchange_form, destination: row.destination, start_date: row.start_date, end_date: row.end_date, content: row.content, budget: row.budget })
  } else {
    dialogTitle.value = '新增交流项目'
    editingId.value = null
    Object.assign(form, { project_name: '', project_type: '国际会议', exchange_form: '学术报告', destination: '', start_date: '', end_date: '', content: '', budget: '' })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  await formRef.value.validate()
  if (editingId.value) {
    await updateAcademicExchange(editingId.value, form)
    ElMessage.success('更新成功')
  } else {
    await createAcademicExchange(form, userId.value)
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
  await reviewAcademicExchange(currentRow.value.id, reviewForm, user.name)
  ElMessage.success('审批成功')
  reviewVisible.value = false
  loadData()
}

const viewDetail = (row) => { currentRow.value = row; detailVisible.value = true }

const handleDelete = async (row) => {
  await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
  await deleteAcademicExchange(row.id)
  ElMessage.success('删除成功')
  loadData()
}

onMounted(loadData)
</script>

<style scoped>
.search-card :deep(.el-card__body) { padding: 16px 20px; }
.stat-col { display: flex; align-items: center; justify-content: center; }
.stat-item { text-align: center; }
.stat-num { font-size: 42px; font-weight: 700; }
.stat-label { font-size: 14px; color: #909399; margin-top: 4px; }
.stat-row { display: flex; align-items: center; margin-bottom: 8px; font-size: 13px; }
</style>
