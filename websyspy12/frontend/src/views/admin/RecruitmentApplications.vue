<template>
  <div class="page-container">
    <div class="page-header">
      <h2>招录申请审批</h2>
    </div>

    <el-card>
      <div class="filter-section">
        <el-row :gutter="20">
          <el-col :span="4">
            <el-select v-model="filters.type" placeholder="招录类型" clearable>
              <el-option label="流动站" value="mobile" />
              <el-option label="工作站" value="workstation" />
            </el-select>
          </el-col>
          <el-col :span="4">
            <el-select v-model="filters.status" placeholder="状态" clearable>
              <el-option label="待审批" value="pending" />
              <el-option label="已通过" value="approved" />
              <el-option label="未通过" value="rejected" />
              <el-option label="已退回" value="returned" />
            </el-select>
          </el-col>
          <el-col :span="4">
            <el-input v-model="filters.keyword" placeholder="工号/姓名" clearable />
          </el-col>
          <el-col :span="4">
            <el-select v-model="filters.year" placeholder="年份" clearable>
              <el-option v-for="year in years" :key="year" :label="year" :value="year" />
            </el-select>
          </el-col>
          <el-col :span="8">
            <el-button type="primary" @click="loadApplications">查询</el-button>
            <el-button @click="resetFilters">重置</el-button>
            <el-button type="success" @click="batchApprove" :disabled="selectedIds.length === 0">
              批量通过
            </el-button>
            <el-button type="danger" @click="batchDelete" :disabled="selectedIds.length === 0">
              批量删除
            </el-button>
          </el-col>
        </el-row>
      </div>

      <el-table
        :data="applications"
        stripe
        border
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="advisor_name" label="导师姓名" />
        <el-table-column prop="employee_id" label="工号" />
        <el-table-column prop="department" label="科室" />
        <el-table-column prop="discipline" label="学科" />
        <el-table-column prop="type" label="类型">
          <template #default="{ row }">
            <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
              {{ row.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="planned_quota" label="拟招名额" />
        <el-table-column prop="year" label="年份" />
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" />
        <el-table-column label="操作" width="250">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button
              v-if="row.status === 'pending'"
              type="success"
              size="small"
              @click="approve(row)"
            >通过</el-button>
            <el-button
              v-if="row.status === 'pending'"
              type="warning"
              size="small"
              @click="returnApplication(row)"
            >退回</el-button>
            <el-button
              v-if="row.status === 'pending'"
              type="danger"
              size="small"
              @click="reject(row)"
            >拒绝</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="detailVisible" title="招录申请详情" width="800px">
      <el-descriptions v-if="currentApplication" :column="2" border>
        <el-descriptions-item label="导师姓名">{{ currentApplication.advisor_name }}</el-descriptions-item>
        <el-descriptions-item label="工号">{{ currentApplication.employee_id }}</el-descriptions-item>
        <el-descriptions-item label="科室">{{ currentApplication.department }}</el-descriptions-item>
        <el-descriptions-item label="学科">{{ currentApplication.discipline }}</el-descriptions-item>
        <el-descriptions-item label="类型">
          {{ currentApplication.type === 'mobile' ? '流动站' : '工作站' }}
        </el-descriptions-item>
        <el-descriptions-item label="拟招名额">{{ currentApplication.planned_quota }}</el-descriptions-item>
        <el-descriptions-item label="年份" :span="2">{{ currentApplication.year }}</el-descriptions-item>
        <el-descriptions-item label="招录要求" :span="2">{{ currentApplication.recruitment_requirements }}</el-descriptions-item>
      </el-descriptions>
      <template #footer>
        <el-button @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/api'

const applications = ref([])
const years = ref([2024, 2025, 2026])
const filters = ref({
  type: null,
  status: null,
  keyword: '',
  year: null
})
const selectedIds = ref([])
const detailVisible = ref(false)
const currentApplication = ref(null)

const loadApplications = async () => {
  try {
    const res = await adminApi.getRecruitmentApplications(filters.value)
    applications.value = res.data || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const resetFilters = () => {
  filters.value = {
    type: null,
    status: null,
    keyword: '',
    year: null
  }
  loadApplications()
}

const handleSelectionChange = (selection) => {
  selectedIds.value = selection.map(item => item.id)
}

const getStatusType = (status) => {
  const types = {
    pending: 'warning',
    approved: 'success',
    rejected: 'danger',
    returned: 'info'
  }
  return types[status] || 'info'
}

const getStatusText = (status) => {
  const texts = {
    pending: '待审批',
    approved: '已通过',
    rejected: '未通过',
    returned: '已退回'
  }
  return texts[status] || status
}

const viewDetail = (row) => {
  currentApplication.value = row
  detailVisible.value = true
}

const approve = async (row) => {
  try {
    await ElMessageBox.confirm('确认通过该招录申请？', '提示')
    await adminApi.approveRecruitmentApplication(row.id)
    ElMessage.success('操作成功')
    loadApplications()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const returnApplication = async (row) => {
  try {
    const { value: reason } = await ElMessageBox.prompt('请输入退回原因', '退回申请')
    await adminApi.returnRecruitmentApplication(row.id, { reject_reason: reason })
    ElMessage.success('操作成功')
    loadApplications()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const reject = async (row) => {
  try {
    const { value: reason } = await ElMessageBox.prompt('请输入拒绝原因', '拒绝申请')
    await adminApi.rejectRecruitmentApplication(row.id, { reject_reason: reason })
    ElMessage.success('操作成功')
    loadApplications()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const batchApprove = async () => {
  try {
    await ElMessageBox.confirm(`确认通过选中的 ${selectedIds.value.length} 条申请？`, '提示')
    await adminApi.batchApproveRecruitmentApplications({ ids: selectedIds.value })
    ElMessage.success('批量操作成功')
    loadApplications()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const batchDelete = async () => {
  try {
    await ElMessageBox.confirm(`确认删除选中的 ${selectedIds.value.length} 条申请？`, '提示', { type: 'warning' })
    await adminApi.batchDeleteRecruitmentApplications({ ids: selectedIds.value })
    ElMessage.success('批量删除成功')
    loadApplications()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

onMounted(() => {
  loadApplications()
})
</script>
