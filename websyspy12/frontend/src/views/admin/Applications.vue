<template>
  <div class="container">
    <div class="page-header">
      <h2>报名申请管理</h2>
    </div>
    
    <div class="page-content">
      <div class="filter-bar">
        <el-select v-model="filters.status" placeholder="状态" clearable style="width: 150px;">
          <el-option label="待处理" value="pending" />
          <el-option label="审核中" value="reviewing" />
          <el-option label="面试中" value="interview" />
          <el-option label="最终审核" value="final_review" />
          <el-option label="预录用" value="pre_admitted" />
          <el-option label="已录取" value="admitted" />
          <el-option label="已拒绝" value="rejected" />
        </el-select>
        <el-select v-model="filters.year" placeholder="年份" clearable style="width: 120px;">
          <el-option v-for="y in years" :key="y" :label="y" :value="y" />
        </el-select>
        <el-input v-model="filters.keyword" placeholder="姓名/工号" clearable style="width: 180px;" />
        <el-button type="primary" @click="loadApplications">查询</el-button>
        <el-button type="success" @click="handleBatchApprove" :disabled="selectedIds.length === 0">
          批量通过当前阶段
        </el-button>
        <el-button type="warning" @click="handleBatchExport" :disabled="selectedIds.length === 0">
          批量导出
        </el-button>
        <el-button type="danger" @click="handleBatchDelete" :disabled="selectedIds.length === 0">
          批量删除
        </el-button>
        <el-upload :action="importUrl" :headers="uploadHeaders" :show-file-list="false" @success="handleImportSuccess">
          <el-button type="info">导入名单</el-button>
        </el-upload>
      </div>

      <el-table :data="applications" v-loading="loading" border @selection-change="handleSelectionChange">
        <el-table-column type="selection" width="50" />
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="student_name" label="申请人" width="100" />
        <el-table-column prop="student_employee_id" label="工号" width="120" />
        <el-table-column prop="advisor_name" label="申请导师" width="100" />
        <el-table-column prop="plan_name" label="招录计划" />
        <el-table-column prop="current_stage" label="当前阶段" width="120">
          <template #default="{ row }">
            <el-tag type="info">{{ getStageText(row.current_stage) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :class="'status-tag status-' + row.status" effect="plain">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="附件" width="80">
          <template #default="{ row }">
            <el-tag v-if="row.attachments && row.attachments.length > 0" type="success">有</el-tag>
            <el-tag v-else type="info">无</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="260">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openDetailDialog(row)">查看</el-button>
            <el-button size="small" type="success" link @click="openStageDialog(row)">
              推进阶段
            </el-button>
            <el-button size="small" type="warning" link @click="openEditDialog(row)">修改状态</el-button>
            <el-button size="small" type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="detailDialogVisible" title="报名申请详情" width="900px">
      <div v-if="currentDetail">
        <el-tabs v-model="activeTab">
          <el-tab-pane label="基本信息" name="basic">
            <el-descriptions :column="2" border>
              <el-descriptions-item label="申请人">{{ currentDetail.student_name }}</el-descriptions-item>
              <el-descriptions-item label="工号">{{ currentDetail.student_employee_id }}</el-descriptions-item>
              <el-descriptions-item label="性别">{{ currentDetail.gender }}</el-descriptions-item>
              <el-descriptions-item label="出生日期">{{ formatDate(currentDetail.birth_date) }}</el-descriptions-item>
              <el-descriptions-item label="身份证号">{{ currentDetail.id_card }}</el-descriptions-item>
              <el-descriptions-item label="电话">{{ currentDetail.phone }}</el-descriptions-item>
              <el-descriptions-item label="邮箱">{{ currentDetail.email }}</el-descriptions-item>
              <el-descriptions-item label="民族">{{ currentDetail.ethnicity }}</el-descriptions-item>
              <el-descriptions-item label="政治面貌">{{ currentDetail.political_status }}</el-descriptions-item>
              <el-descriptions-item label="婚姻状况">{{ currentDetail.marital_status }}</el-descriptions-item>
              <el-descriptions-item label="最高学历">{{ currentDetail.education }}</el-descriptions-item>
              <el-descriptions-item label="最高学位">{{ currentDetail.degree }}</el-descriptions-item>
              <el-descriptions-item label="毕业院校">{{ currentDetail.graduation_school }}</el-descriptions-item>
              <el-descriptions-item label="毕业时间">{{ formatDate(currentDetail.graduation_date) }}</el-descriptions-item>
              <el-descriptions-item label="所学专业">{{ currentDetail.major }}</el-descriptions-item>
              <el-descriptions-item label="申请导师">{{ currentDetail.advisor_name }}</el-descriptions-item>
              <el-descriptions-item label="招录计划">{{ currentDetail.plan_name }}</el-descriptions-item>
              <el-descriptions-item label="研究方向">{{ currentDetail.research_direction }}</el-descriptions-item>
              <el-descriptions-item label="当前阶段">
                <el-tag type="info">{{ getStageText(currentDetail.current_stage) }}</el-tag>
              </el-descriptions-item>
              <el-descriptions-item label="状态">
                <el-tag :class="'status-tag status-' + currentDetail.status" effect="plain">
                  {{ getStatusText(currentDetail.status) }}
                </el-tag>
              </el-descriptions-item>
              <el-descriptions-item label="进站前科研成果" :span="2">
                {{ currentDetail.research_achievements || '无' }}
              </el-descriptions-item>
              <el-descriptions-item label="个人简介" :span="2">
                {{ currentDetail.bio || '无' }}
              </el-descriptions-item>
            </el-descriptions>
          </el-tab-pane>
          <el-tab-pane label="附件材料" name="attachments">
            <div v-if="currentDetail.attachments && currentDetail.attachments.length > 0">
              <el-table :data="currentDetail.attachments" size="small">
                <el-table-column prop="file_name" label="文件名" />
                <el-table-column prop="file_type" label="类型" width="100" />
                <el-table-column prop="file_size" label="大小" width="100" />
                <el-table-column label="操作" width="150">
                  <template #default="{ row }">
                    <el-button size="small" type="primary" link @click="previewAttachment(row)">预览</el-button>
                    <el-button size="small" type="success" link @click="downloadAttachment(row)">下载</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </div>
            <div v-else style="text-align: center; padding: 40px; color: #909399;">
              暂无附件材料
            </div>
          </el-tab-pane>
          <el-tab-pane label="审批记录" name="approvals">
            <div v-if="currentDetail.approval_records && currentDetail.approval_records.length > 0">
              <el-timeline>
                <el-timeline-item
                  v-for="(record, index) in currentDetail.approval_records"
                  :key="index"
                  :timestamp="formatTime(record.created_at)"
                  :type="record.status === 'approved' ? 'success' : record.status === 'rejected' ? 'danger' : 'warning'"
                >
                  <h4>{{ getStageText(record.stage) }} - {{ getApprovalStatusText(record.status) }}</h4>
                  <p>审批人：{{ record.approver_name || '系统' }}</p>
                  <p v-if="record.comments">意见：{{ record.comments }}</p>
                </el-timeline-item>
              </el-timeline>
            </div>
            <div v-else style="text-align: center; padding: 40px; color: #909399;">
              暂无审批记录
            </div>
          </el-tab-pane>
        </el-tabs>
      </div>
    </el-dialog>

    <el-dialog v-model="stageDialogVisible" title="推进审批阶段" width="500px">
      <div v-if="currentDetail">
        <el-descriptions :column="1" border size="small">
          <el-descriptions-item label="申请人">{{ currentDetail.student_name }}</el-descriptions-item>
          <el-descriptions-item label="当前阶段">
            <el-tag type="info">{{ getStageText(currentDetail.current_stage) }}</el-tag>
          </el-descriptions-item>
        </el-descriptions>
        <el-form :model="stageForm" :rules="stageRules" ref="stageFormRef" label-width="100px" style="margin-top: 20px;">
          <el-form-item label="下一阶段" prop="next_stage">
            <el-select v-model="stageForm.next_stage" style="width: 100%;">
              <el-option 
                v-for="stage in nextStages" 
                :key="stage.value" 
                :label="stage.label" 
                :value="stage.value" 
              />
            </el-select>
          </el-form-item>
          <el-form-item label="审批意见" prop="comments">
            <el-input v-model="stageForm.comments" type="textarea" :rows="3" placeholder="请输入审批意见（可选）" />
          </el-form-item>
        </el-form>
      </div>
      <template #footer>
        <el-button @click="stageDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmStage">确认推进</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="editDialogVisible" title="修改状态" width="500px">
      <el-form :model="editForm" :rules="editRules" ref="editFormRef" label-width="100px">
        <el-form-item label="当前状态" prop="status">
          <el-select v-model="editForm.status" style="width: 100%;">
            <el-option label="待处理" value="pending" />
            <el-option label="审核中" value="reviewing" />
            <el-option label="面试中" value="interview" />
            <el-option label="最终审核" value="final_review" />
            <el-option label="预录用" value="pre_admitted" />
            <el-option label="已录取" value="admitted" />
            <el-option label="已拒绝" value="rejected" />
          </el-select>
        </el-form-item>
        <el-form-item label="当前阶段" prop="current_stage">
          <el-select v-model="editForm.current_stage" style="width: 100%;">
            <el-option label="资料初审" value="document_review" />
            <el-option label="导师面试" value="advisor_interview" />
            <el-option label="学院管理员审核" value="admin_review" />
            <el-option label="预录用" value="pre_admission" />
          </el-select>
        </el-form-item>
        <el-form-item label="修改原因" prop="comments">
          <el-input v-model="editForm.comments" type="textarea" :rows="3" placeholder="请输入修改原因（可选）" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmEdit">确认修改</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminAPI, commonAPI } from '@/api'
import { useUserStore } from '@/store'
import dayjs from 'dayjs'

const userStore = useUserStore()
const loading = ref(false)
const applications = ref([])
const selectedIds = ref([])
const detailDialogVisible = ref(false)
const stageDialogVisible = ref(false)
const editDialogVisible = ref(false)
const currentDetail = ref(null)
const activeTab = ref('basic')
const stageFormRef = ref(null)
const editFormRef = ref(null)

const filters = reactive({
  status: '',
  year: '',
  keyword: ''
})

const stageForm = reactive({
  next_stage: '',
  comments: ''
})

const editForm = reactive({
  status: '',
  current_stage: '',
  comments: ''
})

const stageRules = {
  next_stage: [{ required: true, message: '请选择下一阶段', trigger: 'change' }]
}

const editRules = {
  status: [{ required: true, message: '请选择状态', trigger: 'change' }],
  current_stage: [{ required: true, message: '请选择阶段', trigger: 'change' }]
}

const importUrl = computed(() => {
  return commonAPI.getImportUrl()
})

const uploadHeaders = computed(() => ({
  'Authorization': `Bearer ${userStore.token}`
}))

const years = computed(() => {
  const currentYear = dayjs().year()
  return Array.from({ length: 5 }, (_, i) => currentYear - i)
})

const nextStages = computed(() => {
  if (!currentDetail.value) return []
  const stages = [
    { value: 'document_review', label: '资料初审' },
    { value: 'advisor_interview', label: '导师面试' },
    { value: 'admin_review', label: '学院管理员审核' },
    { value: 'pre_admission', label: '预录用' },
    { value: 'admission', label: '正式录取' }
  ]
  const currentIndex = stages.findIndex(s => s.value === currentDetail.value.current_stage)
  return stages.slice(currentIndex + 1)
})

onMounted(() => {
  loadApplications()
})

async function loadApplications() {
  loading.value = true
  try {
    const params = {}
    if (filters.status) params.status = filters.status
    if (filters.year) params.year = filters.year
    let data = await adminAPI.getApplications(params)
    if (filters.keyword) {
      const keyword = filters.keyword.toLowerCase()
      data = data.filter(a => 
        a.student_name?.includes(keyword) ||
        a.student_employee_id?.includes(keyword)
      )
    }
    applications.value = data
  } catch (error) {
    ElMessage.error('加载报名申请列表失败')
  } finally {
    loading.value = false
  }
}

function handleSelectionChange(selection) {
  selectedIds.value = selection.map(item => item.id)
}

function openDetailDialog(row) {
  currentDetail.value = { ...row }
  activeTab.value = 'basic'
  detailDialogVisible.value = true
}

function openStageDialog(row) {
  currentDetail.value = { ...row }
  stageForm.next_stage = ''
  stageForm.comments = ''
  stageDialogVisible.value = true
}

function openEditDialog(row) {
  editForm.status = row.status
  editForm.current_stage = row.current_stage
  editForm.comments = ''
  currentDetail.value = { ...row }
  editDialogVisible.value = true
}

async function confirmStage() {
  if (!stageFormRef.value) return
  await stageFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await adminAPI.updateApplicationStage(currentDetail.value.id, stageForm)
        ElMessage.success('阶段推进成功')
        stageDialogVisible.value = false
        loadApplications()
      } catch (error) {
        ElMessage.error('操作失败')
      }
    }
  })
}

async function confirmEdit() {
  if (!editFormRef.value) return
  await editFormRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await adminAPI.updateApplicationStatus(currentDetail.value.id, editForm)
        ElMessage.success('状态修改成功')
        editDialogVisible.value = false
        loadApplications()
      } catch (error) {
        ElMessage.error('操作失败')
      }
    }
  })
}

async function handleDelete(row) {
  await ElMessageBox.confirm(`确定要删除"${row.student_name}"的报名申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.deleteApplication(row.id)
    ElMessage.success('删除成功')
    loadApplications()
  } catch (error) {
    ElMessage.error('删除失败')
  }
}

async function handleBatchApprove() {
  await ElMessageBox.confirm(`确定要批量通过选中的 ${selectedIds.value.length} 条申请的当前阶段吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.batchApproveApplications({ ids: selectedIds.value })
    ElMessage.success('批量审批成功')
    loadApplications()
  } catch (error) {
    ElMessage.error('批量操作失败')
  }
}

async function handleBatchExport() {
  try {
    const blob = await adminAPI.exportApplications({ ids: selectedIds.value })
    const url = window.URL.createObjectURL(new Blob([blob]))
    const link = document.createElement('a')
    link.href = url
    link.download = `applications_${dayjs().format('YYYYMMDD')}.xlsx`
    link.click()
    window.URL.revokeObjectURL(url)
    ElMessage.success('导出成功')
  } catch (error) {
    ElMessage.error('导出失败')
  }
}

async function handleBatchDelete() {
  await ElMessageBox.confirm(`确定要批量删除选中的 ${selectedIds.value.length} 条申请吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.batchDeleteApplications({ ids: selectedIds.value })
    ElMessage.success('批量删除成功')
    loadApplications()
  } catch (error) {
    ElMessage.error('批量操作失败')
  }
}

function handleImportSuccess(response) {
  if (response.code === 200 || response.detail) {
    ElMessage.success('导入成功')
    loadApplications()
  } else {
    ElMessage.error('导入失败')
  }
}

function previewAttachment(attachment) {
  window.open(commonAPI.getFileUrl(attachment.id), '_blank')
}

function downloadAttachment(attachment) {
  window.open(commonAPI.getFileUrl(attachment.id) + '?download=1', '_blank')
}

function getStageText(stage) {
  const map = {
    document_review: '资料初审',
    advisor_interview: '导师面试',
    admin_review: '学院管理员审核',
    pre_admission: '预录用',
    admission: '正式录取'
  }
  return map[stage] || stage
}

function getStatusText(status) {
  const map = {
    pending: '待处理',
    reviewing: '审核中',
    interview: '面试中',
    final_review: '最终审核',
    pre_admitted: '预录用',
    admitted: '已录取',
    rejected: '已拒绝'
  }
  return map[status] || status
}

function getApprovalStatusText(status) {
  const map = {
    approved: '通过',
    rejected: '拒绝',
    returned: '退回',
    pending: '待处理'
  }
  return map[status] || status
}

function formatDate(date) {
  return date ? dayjs(date).format('YYYY-MM-DD') : '-'
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}
</script>
