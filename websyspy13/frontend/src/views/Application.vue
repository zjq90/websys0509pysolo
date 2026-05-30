<template>
  <div class="application-page">
    <el-card shadow="hover">
      <template #header>
        <div style="display:flex;justify-content:space-between;align-items:center">
          <span style="font-weight:600">进出站申请</span>
          <el-button type="primary" v-if="user.role === 'postdoc'" @click="showApplyDialog"><el-icon><Plus /></el-icon> 新建申请</el-button>
        </div>
      </template>

      <div style="margin-bottom:16px;display:flex;gap:12px;flex-wrap:wrap">
        <el-select v-model="filters.application_type" placeholder="申请类型" clearable style="width:150px" @change="loadData">
          <el-option label="全部" value="all" /><el-option label="进站" value="entry" />
          <el-option label="提前出站" value="early_exit" /><el-option label="延期出站" value="extension_exit" />
          <el-option label="退站" value="withdraw" />
        </el-select>
        <el-select v-model="filters.status" placeholder="审批状态" clearable style="width:150px" @change="loadData">
          <el-option label="全部" value="all" /><el-option label="待审批" value="pending" />
          <el-option label="已通过" value="approved" /><el-option label="未通过" value="rejected" />
          <el-option label="已退回" value="returned" />
        </el-select>
        <el-input v-model="filters.keyword" placeholder="搜索姓名/工号/科室" clearable style="width:220px" @clear="loadData">
          <template #append><el-button @click="loadData"><el-icon><Search /></el-icon></el-button></template>
        </el-input>
      </div>

      <el-table :data="tableData" border stripe @selection-change="handleSelectionChange">
        <el-table-column type="selection" width="50" v-if="user.role === 'admin'" />
        <el-table-column prop="real_name" label="申请人" width="100" />
        <el-table-column prop="application_type" label="申请类型" width="120">
          <template #default="{ row }">
            <el-tag :type="typeTagMap[row.application_type]">{{ typeNameMap[row.application_type] || row.application_type }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="employee_no" label="工号" width="120" />
        <el-table-column prop="department" label="科室" width="160" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="statusTagMap[row.status]">{{ statusNameMap[row.status] || row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="reason" label="申请理由" show-overflow-tooltip />
        <el-table-column prop="created_at" label="申请时间" width="170">
          <template #default="{ row }">{{ row.created_at?.substring(0, 16) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="viewDetail(row)">查看</el-button>
            <el-button size="small" type="primary" v-if="user.role === 'admin' && row.status === 'pending'" @click="handleReview(row, 'approved')">通过</el-button>
            <el-button size="small" type="danger" v-if="user.role === 'admin' && row.status === 'pending'" @click="handleReview(row, 'rejected')">拒绝</el-button>
          </template>
        </el-table-column>
      </el-table>

      <div style="margin-top:16px;display:flex;justify-content:space-between;align-items:center">
        <el-button type="warning" v-if="user.role === 'admin' && selectedRows.length" @click="batchReviewAction('approved')">批量通过({{ selectedRows.length }})</el-button>
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" :page-sizes="[10,20,50]" layout="total, sizes, prev, pager, next" @change="loadData" />
      </div>
    </el-card>

    <el-dialog v-model="applyVisible" title="新建进出站申请" width="650px" destroy-on-close>
      <el-form :model="applyForm" label-width="100px">
        <el-form-item label="申请类型" required>
          <el-select v-model="applyForm.application_type" style="width:100%">
            <el-option label="进站" value="entry" /><el-option label="提前出站" value="early_exit" />
            <el-option label="延期出站" value="extension_exit" /><el-option label="退站" value="withdraw" />
          </el-select>
        </el-form-item>
        <el-row :gutter="20">
          <el-col :span="12"><el-form-item label="工号"><el-input v-model="applyForm.employee_no" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="科室"><el-input v-model="applyForm.department" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="站点类型" v-if="applyForm.application_type === 'entry'">
          <el-select v-model="applyForm.station_type" style="width:100%">
            <el-option label="工作站" value="workstation" /><el-option label="流动站" value="mobile_station" />
          </el-select>
        </el-form-item>
        <el-row :gutter="20" v-if="applyForm.application_type === 'entry'">
          <el-col :span="12"><el-form-item label="进站日期"><el-date-picker v-model="applyForm.entry_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="预计出站日期"><el-date-picker v-model="applyForm.expected_exit_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item></el-col>
        </el-row>
        <el-form-item label="延期月数" v-if="applyForm.application_type === 'extension_exit'">
          <el-input-number v-model="applyForm.extension_months" :min="1" :max="24" />
        </el-form-item>
        <el-form-item label="申请理由" required>
          <el-input v-model="applyForm.reason" type="textarea" :rows="4" placeholder="请详细说明申请理由" />
        </el-form-item>
        <el-form-item label="上传材料">
          <el-upload :action="'/api/upload/'" :on-success="handleUploadSuccess" :file-list="fileList" :multiple="true">
            <el-button type="primary"><el-icon><Upload /></el-icon> 选择文件</el-button>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="applyVisible = false">取消</el-button>
        <el-button type="primary" @click="submitApply">提交申请</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="申请详情" width="600px">
      <el-descriptions :column="2" border v-if="currentRow">
        <el-descriptions-item label="申请人">{{ currentRow.real_name }}</el-descriptions-item>
        <el-descriptions-item label="申请类型">{{ typeNameMap[currentRow.application_type] }}</el-descriptions-item>
        <el-descriptions-item label="工号">{{ currentRow.employee_no }}</el-descriptions-item>
        <el-descriptions-item label="科室">{{ currentRow.department }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ statusNameMap[currentRow.status] }}</el-descriptions-item>
        <el-descriptions-item label="申请时间">{{ currentRow.created_at?.substring(0,16) }}</el-descriptions-item>
        <el-descriptions-item label="申请理由" :span="2">{{ currentRow.reason }}</el-descriptions-item>
        <el-descriptions-item label="审批意见" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getApplications, createApplication, reviewApplication, batchReview } from '../api/application'

const user = computed(() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })

const typeNameMap = { entry: '进站', early_exit: '提前出站', extension_exit: '延期出站', withdraw: '退站' }
const typeTagMap = { entry: 'primary', early_exit: 'warning', extension_exit: '', withdraw: 'danger' }
const statusNameMap = { pending: '待审批', approved: '已通过', rejected: '未通过', returned: '已退回' }
const statusTagMap = { pending: 'warning', approved: 'success', rejected: 'danger', returned: 'info' }

const filters = ref({ application_type: 'all', status: 'all', keyword: '' })
const tableData = ref([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const selectedRows = ref([])

const applyVisible = ref(false)
const applyForm = ref({ application_type: 'entry' })
const fileList = ref([])
const detailVisible = ref(false)
const currentRow = ref(null)

const loadData = async () => {
  try {
    const params = { page: page.value, page_size: pageSize.value }
    if (filters.value.application_type && filters.value.application_type !== 'all') params.application_type = filters.value.application_type
    if (filters.value.status && filters.value.status !== 'all') params.status = filters.value.status
    if (filters.value.keyword) params.keyword = filters.value.keyword
    if (user.value.role === 'postdoc') params.user_id = user.value.id
    const res = await getApplications(params)
    tableData.value = res.items || []
    total.value = res.total || 0
  } catch {}
}

const handleSelectionChange = (rows) => { selectedRows.value = rows }

const showApplyDialog = () => { applyForm.value = { application_type: 'entry' }; fileList.value = []; applyVisible.value = true }

const handleUploadSuccess = (res) => {
  if (!applyForm.value.materials) applyForm.value.materials = '[]'
  const arr = JSON.parse(applyForm.value.materials)
  arr.push(res.path)
  applyForm.value.materials = JSON.stringify(arr)
}

const submitApply = async () => {
  if (!applyForm.value.application_type || !applyForm.value.reason) {
    ElMessage.warning('请填写申请类型和理由'); return
  }
  applyForm.value.application_date = new Date().toISOString().substring(0, 10)
  try {
    await createApplication(applyForm.value, user.value.id)
    ElMessage.success('申请提交成功')
    applyVisible.value = false
    loadData()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '提交失败') }
}

const viewDetail = (row) => { currentRow.value = row; detailVisible.value = true }

const handleReview = async (row, status) => {
  const comment = await ElMessageBox.prompt('请输入审批意见（可选）', '审批确认', {
    confirmButtonText: status === 'approved' ? '通过' : '拒绝',
    type: status === 'approved' ? 'success' : 'warning'
  }).catch(() => ({ value: '' }))

  try {
    await reviewApplication(row.id, { status, review_comment: comment.value }, user.value.id)
    ElMessage.success('审批成功'); loadData()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '审批失败') }
}

const batchReviewAction = async (status) => {
  await ElMessageBox.confirm(`确定批量通过${selectedRows.value.length}条申请?`, '批量审批', { type: 'warning' })
  try {
    await batchReview({ application_ids: selectedRows.value.map(r => r.id), status }, user.value.id)
    ElMessage.success('批量审批成功'); loadData()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '审批失败') }
}

onMounted(() => loadData())
</script>

<style scoped>
.application-page { background: #fff; border-radius: 8px; }
</style>
