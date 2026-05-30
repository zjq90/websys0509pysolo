<template>
  <div class="approval-page">
    <el-card shadow="hover">
      <template #header><span style="font-weight:600">审批管理</span></template>

      <div style="margin-bottom:16px;display:flex;gap:12px;flex-wrap:wrap">
        <el-radio-group v-model="statusFilter" @change="loadData">
          <el-radio-button value="pending">待审批</el-radio-button>
          <el-radio-button value="approved">已同意</el-radio-button>
          <el-radio-button value="rejected">已拒绝</el-radio-button>
        </el-radio-group>
        <el-input v-model="keyword" placeholder="搜索姓名/工号/科室" clearable style="width:250px" @clear="loadData">
          <template #append><el-button @click="loadData"><el-icon><Search /></el-icon></el-button></template>
        </el-input>
      </div>

      <el-table :data="tableData" border stripe @selection-change="handleSelectionChange">
        <el-table-column type="selection" width="50" />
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
        <el-table-column prop="review_comment" label="审批意见" show-overflow-tooltip />
        <el-table-column prop="created_at" label="申请时间" width="170">
          <template #default="{ row }">{{ row.created_at?.substring(0, 16) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="viewDetail(row)">查看</el-button>
            <template v-if="row.status === 'pending'">
              <el-button size="small" type="primary" @click="handleReview(row, 'approved')">通过</el-button>
              <el-button size="small" type="danger" @click="handleReview(row, 'rejected')">拒绝</el-button>
              <el-button size="small" type="warning" @click="handleReview(row, 'returned')">退回</el-button>
            </template>
          </template>
        </el-table-column>
      </el-table>

      <div style="margin-top:16px;display:flex;justify-content:space-between;align-items:center">
        <div>
          <el-button type="primary" :disabled="!selectedRows.length" @click="batchAction('approved')">批量通过</el-button>
          <el-button type="danger" :disabled="!selectedRows.length" @click="batchAction('rejected')">批量拒绝</el-button>
          <span v-if="selectedRows.length" style="margin-left:8px;color:#909399">已选 {{ selectedRows.length }} 条</span>
        </div>
        <el-pagination v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadData" />
      </div>
    </el-card>

    <el-dialog v-model="detailVisible" title="申请详情" width="600px">
      <el-descriptions :column="2" border v-if="currentRow">
        <el-descriptions-item label="申请人">{{ currentRow.real_name }}</el-descriptions-item>
        <el-descriptions-item label="申请类型">{{ typeNameMap[currentRow.application_type] }}</el-descriptions-item>
        <el-descriptions-item label="工号">{{ currentRow.employee_no }}</el-descriptions-item>
        <el-descriptions-item label="科室">{{ currentRow.department }}</el-descriptions-item>
        <el-descriptions-item label="进站日期">{{ currentRow.entry_date || '-' }}</el-descriptions-item>
        <el-descriptions-item label="预计出站日期">{{ currentRow.expected_exit_date || '-' }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ statusNameMap[currentRow.status] }}</el-descriptions-item>
        <el-descriptions-item label="申请时间">{{ currentRow.created_at?.substring(0,16) }}</el-descriptions-item>
        <el-descriptions-item label="申请理由" :span="2">{{ currentRow.reason }}</el-descriptions-item>
        <el-descriptions-item label="审批意见" :span="2">{{ currentRow.review_comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getApplications, reviewApplication, batchReview } from '../api/application'

const typeNameMap = { entry: '进站', early_exit: '提前出站', extension_exit: '延期出站', withdraw: '退站' }
const typeTagMap = { entry: 'primary', early_exit: 'warning', extension_exit: '', withdraw: 'danger' }
const statusNameMap = { pending: '待审批', approved: '已通过', rejected: '未通过', returned: '已退回' }
const statusTagMap = { pending: 'warning', approved: 'success', rejected: 'danger', returned: 'info' }

const statusFilter = ref('pending')
const keyword = ref('')
const tableData = ref([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const selectedRows = ref([])
const detailVisible = ref(false)
const currentRow = ref(null)

const user = (() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })()

const loadData = async () => {
  try {
    const params = { page: page.value, page_size: pageSize.value, status: statusFilter.value }
    if (keyword.value) params.keyword = keyword.value
    const res = await getApplications(params)
    tableData.value = res.items || []
    total.value = res.total || 0
  } catch {}
}

const handleSelectionChange = (rows) => { selectedRows.value = rows }
const viewDetail = (row) => { currentRow.value = row; detailVisible.value = true }

const handleReview = async (row, status) => {
  const comment = await ElMessageBox.prompt('请输入审批意见（可选）', '审批确认', {
    confirmButtonText: status === 'approved' ? '通过' : status === 'rejected' ? '拒绝' : '退回',
    type: status === 'approved' ? 'success' : 'warning'
  }).catch(() => ({ value: '' }))

  try { await reviewApplication(row.id, { status, review_comment: comment.value }, user.id); ElMessage.success('审批成功'); loadData() }
  catch (e) { ElMessage.error(e.response?.data?.detail || '审批失败') }
}

const batchAction = async (status) => {
  await ElMessageBox.confirm(`确定批量操作${selectedRows.value.length}条申请?`, '确认', { type: 'warning' })
  try {
    await batchReview({ application_ids: selectedRows.value.map(r => r.id), status }, user.id)
    ElMessage.success('批量审批成功'); loadData()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '操作失败') }
}

onMounted(() => loadData())
</script>

<style scoped>
.approval-page { background: #fff; border-radius: 8px; }
</style>
