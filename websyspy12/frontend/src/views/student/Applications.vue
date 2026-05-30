<template>
  <div class="container">
    <div class="page-header">
      <h2>我的报名申请</h2>
    </div>
    
    <div class="page-content">
      <div class="filter-bar">
        <el-select v-model="filters.status" placeholder="状态" clearable style="width: 150px;">
          <el-option label="待处理" value="pending" />
          <el-option label="审核中" value="reviewing" />
          <el-option label="面试中" value="interview" />
          <el-option label="预录用" value="pre_admitted" />
          <el-option label="已录取" value="admitted" />
          <el-option label="已拒绝" value="rejected" />
        </el-select>
        <el-button type="primary" @click="loadApplications">查询</el-button>
        <el-button type="primary" @click="goToPortal">
          <el-icon><Plus /></el-icon>
          提交新申请
        </el-button>
      </div>

      <el-table :data="applications" v-loading="loading" border>
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="plan_name" label="招录计划" />
        <el-table-column prop="advisor_name" label="申请导师" width="100" />
        <el-table-column prop="research_direction" label="研究方向" show-overflow-tooltip />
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
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openDetailDialog(row)">查看</el-button>
            <el-button v-if="row.status === 'returned'" size="small" type="warning" link @click="openEditDialog(row)">
              修改
            </el-button>
            <el-button v-if="row.status === 'pending'" size="small" type="danger" link @click="handleDelete(row)">
              撤回
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="detailDialogVisible" title="申请详情" width="900px">
      <div v-if="currentDetail">
        <el-tabs v-model="activeTab">
          <el-tab-pane label="基本信息" name="basic">
            <el-descriptions :column="2" border>
              <el-descriptions-item label="申请人">{{ currentDetail.student_name }}</el-descriptions-item>
              <el-descriptions-item label="工号">{{ currentDetail.student_employee_id }}</el-descriptions-item>
              <el-descriptions-item label="性别">{{ currentDetail.gender }}</el-descriptions-item>
              <el-descriptions-item label="出生日期">{{ formatDate(currentDetail.birth_date) }}</el-descriptions-item>
              <el-descriptions-item label="电话">{{ currentDetail.phone }}</el-descriptions-item>
              <el-descriptions-item label="邮箱">{{ currentDetail.email }}</el-descriptions-item>
              <el-descriptions-item label="最高学历">{{ currentDetail.education }}</el-descriptions-item>
              <el-descriptions-item label="最高学位">{{ currentDetail.degree }}</el-descriptions-item>
              <el-descriptions-item label="毕业院校">{{ currentDetail.graduation_school }}</el-descriptions-item>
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

    <el-dialog v-model="editDialogVisible" title="修改报名申请" width="700px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="研究方向" prop="research_direction">
              <el-input v-model="form.research_direction" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联系电话" prop="phone">
              <el-input v-model="form.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="电子邮箱" prop="email">
              <el-input v-model="form.email" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="进站前科研成果" prop="research_achievements">
              <el-input v-model="form.research_achievements" type="textarea" :rows="4" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="个人简介" prop="bio">
              <el-input v-model="form.bio" type="textarea" :rows="3" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="附件材料">
              <el-upload
                :action="uploadUrl"
                :headers="uploadHeaders"
                :file-list="fileList"
                :on-success="handleUploadSuccess"
                :before-remove="beforeRemove"
                multiple
                list-type="text"
              >
                <el-button type="primary" size="small">
                  <el-icon><Upload /></el-icon>
                  上传附件
                </el-button>
                <template #tip>
                  <div style="color: #909399; font-size: 12px; margin-top: 8px;">
                    支持PDF、Word、图片等格式，单个文件不超过10MB
                  </div>
                </template>
              </el-upload>
            </el-form-item>
          </el-col>
        </el-row>
        <template #footer>
          <el-button @click="editDialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">重新提交</el-button>
        </template>
      </el-form>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { studentAPI, commonAPI } from '@/api'
import { useUserStore } from '@/store'
import { Plus, Upload } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const router = useRouter()
const userStore = useUserStore()

const loading = ref(false)
const applications = ref([])
const detailDialogVisible = ref(false)
const editDialogVisible = ref(false)
const currentDetail = ref(null)
const activeTab = ref('basic')
const formRef = ref(null)
const fileList = ref([])

const filters = reactive({
  status: ''
})

const form = reactive({
  id: null,
  research_direction: '',
  phone: '',
  email: '',
  research_achievements: '',
  bio: '',
  attachment_ids: []
})

const rules = {
  research_direction: [{ required: true, message: '请输入研究方向', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  email: [{ required: true, message: '请输入电子邮箱', trigger: 'blur' }]
}

const uploadUrl = computed(() => commonAPI.getUploadUrl())
const uploadHeaders = computed(() => ({
  'Authorization': `Bearer ${userStore.token}`
}))

onMounted(() => {
  loadApplications()
})

async function loadApplications() {
  loading.value = true
  try {
    const params = {}
    if (filters.status) params.status = filters.status
    applications.value = await studentAPI.getMyApplications(params)
  } catch (error) {
    ElMessage.error('加载申请列表失败')
  } finally {
    loading.value = false
  }
}

function goToPortal() {
  router.push('/portal')
}

function openDetailDialog(row) {
  currentDetail.value = { ...row }
  activeTab.value = 'basic'
  detailDialogVisible.value = true
}

function openEditDialog(row) {
  Object.assign(form, { ...row, id: row.id })
  fileList.value = (row.attachments || []).map(a => ({
    name: a.file_name,
    url: commonAPI.getFileUrl(a.id),
    id: a.id
  }))
  form.attachment_ids = (row.attachments || []).map(a => a.id)
  editDialogVisible.value = true
}

function handleUploadSuccess(response, file) {
  if (response.id) {
    form.attachment_ids.push(response.id)
    file.id = response.id
    ElMessage.success('上传成功')
  } else {
    ElMessage.error('上传失败')
  }
}

function beforeRemove(file) {
  const index = form.attachment_ids.indexOf(file.id)
  if (index > -1) {
    form.attachment_ids.splice(index, 1)
  }
  return true
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await studentAPI.updateApplication(form.id, form)
        ElMessage.success('申请重新提交成功')
        editDialogVisible.value = false
        loadApplications()
      } catch (error) {
        ElMessage.error('提交失败')
      }
    }
  })
}

async function handleDelete(row) {
  await ElMessageBox.confirm('确定要撤回该报名申请吗？', '提示', {
    type: 'warning'
  })
  try {
    await studentAPI.deleteApplication(row.id)
    ElMessage.success('撤回成功')
    loadApplications()
  } catch (error) {
    ElMessage.error('撤回失败')
  }
}

function previewAttachment(attachment) {
  window.open(commonAPI.getFileUrl(attachment.id), '_blank')
}

function downloadAttachment(attachment) {
  window.open(commonAPI.getFileUrl(attachment.id) + '?download=1', '_blank')
}

function formatDate(date) {
  return date ? dayjs(date).format('YYYY-MM-DD') : '-'
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}

function getStageText(stage) {
  const map = {
    document_review: '资料初审',
    advisor_interview: '导师面试',
    admin_review: '学院审核',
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
    rejected: '已拒绝',
    returned: '已退回'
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
</script>
