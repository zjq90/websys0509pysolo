<template>
  <div class="container">
    <div class="page-header">
      <h2>博士后导师资格申请</h2>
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
        <el-button type="primary" @click="loadQualifications">查询</el-button>
        <el-button type="primary" @click="openCreateDialog">
          <el-icon><Plus /></el-icon>
          新增申请
        </el-button>
      </div>

      <el-table :data="qualifications" v-loading="loading" border>
        <el-table-column prop="id" label="ID" width="60" />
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
        <el-table-column prop="mobile_station_unit" label="合作流动站单位" />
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
        <el-table-column label="操作" width="180">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openDetailDialog(row)">查看</el-button>
            <el-button v-if="row.status === 'returned'" size="small" type="warning" link @click="openEditDialog(row)">
              修改重提
            </el-button>
            <el-button v-if="row.status === 'pending'" size="small" type="danger" link @click="handleDelete(row)">
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '修改资格申请' : '新增资格申请'" width="700px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="140px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="申请类型" prop="type">
              <el-select v-model="form.type" style="width: 100%;">
                <el-option label="流动站" value="mobile" />
                <el-option label="工作站" value="workstation" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="科室" prop="department">
              <el-input v-model="form.department" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学科" prop="subject">
              <el-input v-model="form.subject" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="职称" prop="title">
              <el-input v-model="form.title" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学历" prop="education">
              <el-select v-model="form.education" style="width: 100%;">
                <el-option label="本科" value="本科" />
                <el-option label="硕士" value="硕士" />
                <el-option label="博士" value="博士" />
                <el-option label="博士后" value="博士后" />
              </el-select>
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
            <el-form-item label="研究方向" prop="research_direction">
              <el-input v-model="form.research_direction" type="textarea" :rows="2" placeholder="请输入主要研究方向" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="合作流动站单位" prop="mobile_station_unit">
              <el-input v-model="form.mobile_station_unit" placeholder="请输入合作流动站单位名称" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="主要学术成就" prop="achievements">
              <el-input v-model="form.achievements" type="textarea" :rows="4" placeholder="请输入主要学术成就、论文、专利等" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="在研项目" prop="research_projects">
              <el-input v-model="form.research_projects" type="textarea" :rows="4" placeholder="请输入目前承担或参与的科研项目和课题" />
            </el-form-item>
          </el-col>
        </el-row>
        <template #footer>
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">提交申请</el-button>
        </template>
      </el-form>
    </el-dialog>

    <el-dialog v-model="detailDialogVisible" title="资格申请详情" width="700px">
      <div v-if="currentDetail">
        <el-descriptions :column="2" border>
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
          <el-descriptions-item label="职称">{{ currentDetail.title }}</el-descriptions-item>
          <el-descriptions-item label="学历">{{ currentDetail.education }}</el-descriptions-item>
          <el-descriptions-item label="电话">{{ currentDetail.phone }}</el-descriptions-item>
          <el-descriptions-item label="邮箱">{{ currentDetail.email }}</el-descriptions-item>
          <el-descriptions-item label="研究方向" :span="2">{{ currentDetail.research_direction }}</el-descriptions-item>
          <el-descriptions-item label="合作流动站单位" :span="2">{{ currentDetail.mobile_station_unit }}</el-descriptions-item>
          <el-descriptions-item label="主要学术成就" :span="2">{{ currentDetail.achievements || '无' }}</el-descriptions-item>
          <el-descriptions-item label="在研项目" :span="2">{{ currentDetail.research_projects || '无' }}</el-descriptions-item>
        </el-descriptions>
        <div v-if="currentDetail.review_comments" style="margin-top: 20px;">
          <h4>审批意见：</h4>
          <p style="color: #606266;">{{ currentDetail.review_comments }}</p>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { advisorAPI } from '@/api'
import { Plus } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const loading = ref(false)
const qualifications = ref([])
const dialogVisible = ref(false)
const detailDialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)
const currentDetail = ref(null)

const filters = reactive({
  type: '',
  status: '',
  year: ''
})

const form = reactive({
  id: null,
  type: 'mobile',
  department: '',
  subject: '',
  title: '',
  education: '',
  phone: '',
  email: '',
  research_direction: '',
  mobile_station_unit: '',
  achievements: '',
  research_projects: ''
})

const rules = {
  type: [{ required: true, message: '请选择申请类型', trigger: 'change' }],
  department: [{ required: true, message: '请输入科室', trigger: 'blur' }],
  subject: [{ required: true, message: '请输入学科', trigger: 'blur' }],
  research_direction: [{ required: true, message: '请输入研究方向', trigger: 'blur' }],
  mobile_station_unit: [{ required: true, message: '请输入合作流动站单位', trigger: 'blur' }]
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
    qualifications.value = await advisorAPI.getAdvisorQualifications(params)
  } catch (error) {
    ElMessage.error('加载资格申请列表失败')
  } finally {
    loading.value = false
  }
}

function openCreateDialog() {
  isEdit.value = false
  resetForm()
  dialogVisible.value = true
}

function openEditDialog(row) {
  isEdit.value = true
  Object.assign(form, { ...row })
  dialogVisible.value = true
}

function openDetailDialog(row) {
  currentDetail.value = row
  detailDialogVisible.value = true
}

function resetForm() {
  Object.assign(form, {
    id: null,
    type: 'mobile',
    department: '',
    subject: '',
    title: '',
    education: '',
    phone: '',
    email: '',
    research_direction: '',
    mobile_station_unit: '',
    achievements: '',
    research_projects: ''
  })
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        if (isEdit.value) {
          await advisorAPI.updateAdvisorQualification(form.id, form)
          ElMessage.success('申请修改提交成功')
        } else {
          await advisorAPI.createAdvisorQualification(form)
          ElMessage.success('申请提交成功')
        }
        dialogVisible.value = false
        loadQualifications()
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '操作失败')
      }
    }
  })
}

async function handleDelete(row) {
  await ElMessageBox.confirm('确定要删除该资格申请吗？', '提示', {
    type: 'warning'
  })
  try {
    await advisorAPI.deleteAdvisorQualification(row.id)
    ElMessage.success('删除成功')
    loadQualifications()
  } catch (error) {
    ElMessage.error('删除失败')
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
