<template>
  <div class="container">
    <div class="page-header">
      <h2>导师资格审批</h2>
    </div>
    
    <div class="page-content">
      <div class="filter-bar">
        <el-select v-model="filters.type" placeholder="类型" clearable style="width: 150px;">
          <el-option label="流动站" value="mobile" />
          <el-option label="工作站" value="workstation" />
        </el-select>
        <el-select v-model="filters.status" placeholder="状态" clearable style="width: 150px;">
          <el-option label="待审批" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="未通过" value="rejected" />
          <el-option label="已退回" value="returned" />
        </el-select>
        <el-select v-model="filters.year" placeholder="年份" clearable style="width: 120px;">
          <el-option v-for="y in years" :key="y" :label="y" :value="y" />
        </el-select>
        <el-input v-model="filters.keyword" placeholder="工号/姓名" clearable style="width: 180px;" />
        <el-button type="primary" @click="loadQualifications">查询</el-button>
        <el-button type="success" @click="handleBatchApprove" :disabled="selectedIds.length === 0">
          批量通过
        </el-button>
        <el-button type="danger" @click="handleBatchDelete" :disabled="selectedIds.length === 0">
          批量删除
        </el-button>
      </div>

      <el-table :data="qualifications" v-loading="loading" border @selection-change="handleSelectionChange">
        <el-table-column type="selection" width="50" />
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="employee_id" label="工号" width="120" />
        <el-table-column prop="applicant_name" label="姓名" width="100" />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
              {{ row.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="department" label="科室" />
        <el-table-column prop="subject" label="学科" />
        <el-table-column prop="research_direction" label="研究方向" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :class="'status-tag status-' + row.status" effect="plain">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openDetailDialog(row)">查看</el-button>
            <el-button v-if="row.status === 'pending'" size="small" type="success" link @click="handleApprove(row)">
              通过
            </el-button>
            <el-button v-if="row.status === 'pending'" size="small" type="warning" link @click="openReturnDialog(row)">
              退回
            </el-button>
            <el-button v-if="row.status === 'pending'" size="small" type="danger" link @click="handleReject(row)">
              拒绝
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="detailDialogVisible" title="资格申请详情" width="800px">
      <div v-if="currentDetail">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="申请人">{{ currentDetail.applicant_name }}</el-descriptions-item>
          <el-descriptions-item label="工号">{{ currentDetail.employee_id }}</el-descriptions-item>
          <el-descriptions-item label="类型">
            <el-tag :type="currentDetail.type === 'mobile' ? 'primary' : 'success'">
              {{ currentDetail.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :class="'status-tag status-' + currentDetail.status" effect="plain">
              {{ getStatusText(currentDetail.status) }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="科室">{{ currentDetail.department }}</el-descriptions-item>
          <el-descriptions-item label="学科">{{ currentDetail.subject }}</el-descriptions-item>
          <el-descriptions-item label="研究方向">{{ currentDetail.research_direction }}</el-descriptions-item>
          <el-descriptions-item label="合作流动站单位">{{ currentDetail.mobile_station_unit }}</el-descriptions-item>
          <el-descriptions-item label="职称">{{ currentDetail.title }}</el-descriptions-item>
          <el-descriptions-item label="学历">{{ currentDetail.education }}</el-descriptions-item>
          <el-descriptions-item label="电话">{{ currentDetail.phone }}</el-descriptions-item>
          <el-descriptions-item label="邮箱">{{ currentDetail.email }}</el-descriptions-item>
          <el-descriptions-item label="主要学术成就" :span="2">
            {{ currentDetail.achievements || '无' }}
          </el-descriptions-item>
          <el-descriptions-item label="在研项目" :span="2">
            {{ currentDetail.research_projects || '无' }}
          </el-descriptions-item>
        </el-descriptions>
        <div v-if="currentDetail.review_comments" style="margin-top: 20px;">
          <h4>审批意见：</h4>
          <p>{{ currentDetail.review_comments }}</p>
        </div>
      </div>
    </el-dialog>

    <el-dialog v-model="returnDialogVisible" title="退回申请" width="500px">
      <el-form :model="returnForm" :rules="returnRules" ref="returnFormRef" label-width="100px">
        <el-form-item label="退回原因" prop="comments">
          <el-input v-model="returnForm.comments" type="textarea" :rows="4" placeholder="请输入退回原因" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="returnDialogVisible = false">取消</el-button>
        <el-button type="warning" @click="confirmReturn">确认退回</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminAPI } from '@/api'
import dayjs from 'dayjs'

const loading = ref(false)
const qualifications = ref([])
const selectedIds = ref([])
const detailDialogVisible = ref(false)
const returnDialogVisible = ref(false)
const currentDetail = ref(null)
const currentId = ref(null)
const returnFormRef = ref(null)

const filters = reactive({
  type: '',
  status: '',
  year: '',
  keyword: ''
})

const returnForm = reactive({
  comments: ''
})

const returnRules = {
  comments: [{ required: true, message: '请输入退回原因', trigger: 'blur' }]
}

const years = computed(() => {
  const currentYear = dayjs().year()
  return Array.from({ length: 5 }, (_, i) => currentYear - i)
})

onMounted(() => {
  loadQualifications()
})

async function loadQualifications() {
  loading.value = true
  try {
    const params = {}
    if (filters.type) params.type = filters.type
    if (filters.status) params.status = filters.status
    if (filters.year) params.year = filters.year
    let data = await adminAPI.getAdvisorQualifications(params)
    if (filters.keyword) {
      const keyword = filters.keyword.toLowerCase()
      data = data.filter(q => 
        q.employee_id?.includes(keyword) ||
        q.applicant_name?.includes(keyword)
      )
    }
    qualifications.value = data
  } catch (error) {
    ElMessage.error('加载资格申请列表失败')
  } finally {
    loading.value = false
  }
}

function handleSelectionChange(selection) {
  selectedIds.value = selection.map(item => item.id)
}

function openDetailDialog(row) {
  currentDetail.value = row
  detailDialogVisible.value = true
}

function openReturnDialog(row) {
  currentId.value = row.id
  returnForm.comments = ''
  returnDialogVisible.value = true
}

async function handleApprove(row) {
  await ElMessageBox.confirm(`确定要通过"${row.applicant_name}"的资格申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.approveAdvisorQualification(row.id)
    ElMessage.success('审批通过')
    loadQualifications()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

async function confirmReturn() {
  if (!returnFormRef.value) return
  await returnFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await adminAPI.returnAdvisorQualification(currentId.value, returnForm)
        ElMessage.success('已退回')
        returnDialogVisible.value = false
        loadQualifications()
      } catch (error) {
        ElMessage.error('操作失败')
      }
    }
  })
}

async function handleReject(row) {
  await ElMessageBox.confirm(`确定要拒绝"${row.applicant_name}"的资格申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.rejectAdvisorQualification(row.id)
    ElMessage.success('已拒绝')
    loadQualifications()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

async function handleBatchApprove() {
  await ElMessageBox.confirm(`确定要批量通过选中的 ${selectedIds.value.length} 条申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.batchApproveQualifications({ ids: selectedIds.value })
    ElMessage.success('批量审批通过')
    loadQualifications()
  } catch (error) {
    ElMessage.error('批量操作失败')
  }
}

async function handleBatchDelete() {
  await ElMessageBox.confirm(`确定要批量删除选中的 ${selectedIds.value.length} 条申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.batchDeleteQualifications({ ids: selectedIds.value })
    ElMessage.success('批量删除成功')
    loadQualifications()
  } catch (error) {
    ElMessage.error('批量操作失败')
  }
}

function getStatusText(status) {
  const map = { pending: '待审批', approved: '已通过', rejected: '未通过', returned: '已退回' }
  return map[status] || status
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}
</script>
