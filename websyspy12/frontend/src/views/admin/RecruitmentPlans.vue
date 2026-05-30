<template>
  <div class="container">
    <div class="page-header">
      <h2>招录计划管理</h2>
    </div>
    
    <div class="page-content">
      <div class="filter-bar">
        <el-select v-model="filters.type" placeholder="招录类型" clearable style="width: 150px;">
          <el-option label="流动站" value="mobile" />
          <el-option label="工作站" value="workstation" />
        </el-select>
        <el-select v-model="filters.year" placeholder="招录年份" clearable style="width: 120px;">
          <el-option v-for="y in years" :key="y" :label="y" :value="y" />
        </el-select>
        <el-select v-model="filters.status" placeholder="发布状态" clearable style="width: 150px;">
          <el-option label="已发布" value="published" />
          <el-option label="未发布" value="draft" />
        </el-select>
        <el-button type="primary" @click="loadPlans">查询</el-button>
        <el-button type="primary" @click="openCreateDialog">
          <el-icon><Plus /></el-icon>
          新增计划
        </el-button>
      </div>

      <el-table :data="plans" v-loading="loading" border>
        <el-table-column prop="id" label="ID" width="60" />
        <el-table-column prop="plan_name" label="计划名称" />
        <el-table-column prop="type" label="招录类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
              {{ row.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="year" label="招录年份" width="100" />
        <el-table-column label="计划时间">
          <template #default="{ row }">
            {{ formatDate(row.start_date) }} 至 {{ formatDate(row.end_date) }}
          </template>
        </el-table-column>
        <el-table-column prop="quota" label="计划名额" width="100" />
        <el-table-column label="导师数量" width="100">
          <template #default="{ row }">
            {{ row.advisor_ids?.length || 0 }} 人
          </template>
        </el-table-column>
        <el-table-column prop="is_published" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_published ? 'success' : 'info'">
              {{ row.is_published ? '已发布' : '未发布' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="280">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openViewDialog(row)">查看</el-button>
            <el-button size="small" type="success" link @click="openEditDialog(row)">编辑</el-button>
            <el-button size="small" type="info" link @click="handleCopy(row)">复制</el-button>
            <el-button v-if="!row.is_published" size="small" type="warning" link @click="handlePublish(row)">发布</el-button>
            <el-button size="small" type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="700px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
        <el-form-item label="计划名称" prop="plan_name">
          <el-input v-model="form.plan_name" />
        </el-form-item>
        <el-form-item label="招录类型" prop="type">
          <el-select v-model="form.type" style="width: 100%;">
            <el-option label="流动站" value="mobile" />
            <el-option label="工作站" value="workstation" />
          </el-select>
        </el-form-item>
        <el-form-item label="招录年份" prop="year">
          <el-date-picker v-model="form.year" type="year" value-format="YYYY" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="开始时间" prop="start_date">
          <el-date-picker v-model="form.start_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="结束时间" prop="end_date">
          <el-date-picker v-model="form.end_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="计划名额" prop="quota">
          <el-input-number v-model="form.quota" :min="1" :max="100" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="招录导师" prop="advisor_ids">
          <el-select v-model="form.advisor_ids" multiple filterable placeholder="请选择导师" style="width: 100%;">
            <el-option v-for="advisor in advisors" :key="advisor.id" :label="`${advisor.real_name} - ${advisor.department}`" :value="advisor.id" />
          </el-select>
          <el-checkbox v-model="selectAllAdvisors" @change="handleSelectAll" style="margin-top: 8px;">
            选择全部导师
          </el-checkbox>
        </el-form-item>
        <el-form-item label="计划描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="viewDialogVisible" title="计划详情" width="700px">
      <div v-if="currentView">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="计划名称">{{ currentView.plan_name }}</el-descriptions-item>
          <el-descriptions-item label="招录年份">{{ currentView.year }}</el-descriptions-item>
          <el-descriptions-item label="招录类型">
            <el-tag :type="currentView.type === 'mobile' ? 'primary' : 'success'">
              {{ currentView.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="计划名额">{{ currentView.quota }} 人</el-descriptions-item>
          <el-descriptions-item label="开始时间">{{ formatDate(currentView.start_date) }}</el-descriptions-item>
          <el-descriptions-item label="结束时间">{{ formatDate(currentView.end_date) }}</el-descriptions-item>
          <el-descriptions-item label="发布状态">
            <el-tag :type="currentView.is_published ? 'success' : 'info'">
              {{ currentView.is_published ? '已发布' : '未发布' }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="创建时间">{{ formatTime(currentView.created_at) }}</el-descriptions-item>
          <el-descriptions-item label="计划描述" :span="2">{{ currentView.description }}</el-descriptions-item>
        </el-descriptions>
        <div style="margin-top: 20px;">
          <h4>招录导师：</h4>
          <el-tag v-for="name in currentView.advisor_names" :key="name" style="margin: 4px;">
            {{ name }}
          </el-tag>
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminAPI } from '@/api'
import { Plus } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const loading = ref(false)
const plans = ref([])
const advisors = ref([])
const dialogVisible = ref(false)
const viewDialogVisible = ref(false)
const isEdit = ref(false)
const isCopy = ref(false)
const formRef = ref(null)
const currentView = ref(null)
const selectAllAdvisors = ref(false)

const filters = reactive({
  type: '',
  year: '',
  status: ''
})

const form = reactive({
  id: null,
  plan_name: '',
  type: 'mobile',
  year: dayjs().format('YYYY'),
  start_date: '',
  end_date: '',
  quota: 10,
  advisor_ids: [],
  description: ''
})

const rules = {
  plan_name: [{ required: true, message: '请输入计划名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择招录类型', trigger: 'change' }],
  year: [{ required: true, message: '请选择招录年份', trigger: 'change' }],
  start_date: [{ required: true, message: '请选择开始时间', trigger: 'change' }],
  end_date: [{ required: true, message: '请选择结束时间', trigger: 'change' }],
  quota: [{ required: true, message: '请输入计划名额', trigger: 'blur' }]
}

const years = computed(() => {
  const currentYear = dayjs().year()
  return Array.from({ length: 5 }, (_, i) => currentYear - i + 1)
})

const dialogTitle = computed(() => {
  if (isCopy.value) return '复制招录计划'
  return isEdit.value ? '编辑招录计划' : '新增招录计划'
})

onMounted(() => {
  loadPlans()
  loadAdvisors()
})

async function loadPlans() {
  loading.value = true
  try {
    const params = {}
    if (filters.type) params.type = filters.type
    if (filters.year) params.year = filters.year
    let data = await adminAPI.getRecruitmentPlans(params)
    if (filters.status === 'published') {
      data = data.filter(p => p.is_published)
    } else if (filters.status === 'draft') {
      data = data.filter(p => !p.is_published)
    }
    plans.value = data
  } catch (error) {
    ElMessage.error('加载招录计划失败')
  } finally {
    loading.value = false
  }
}

async function loadAdvisors() {
  try {
    const data = await adminAPI.getAdvisorLibrary()
    advisors.value = data
  } catch (error) {
    console.error('加载导师列表失败:', error)
  }
}

function openCreateDialog() {
  isEdit.value = false
  isCopy.value = false
  resetForm()
  dialogVisible.value = true
}

function openEditDialog(row) {
  isEdit.value = true
  isCopy.value = false
  Object.assign(form, { ...row })
  selectAllAdvisors.value = false
  dialogVisible.value = true
}

function openViewDialog(row) {
  currentView.value = { ...row }
  const advisorNames = (row.advisor_ids || []).map(id => {
    const advisor = advisors.value.find(a => a.id === id)
    return advisor ? advisor.real_name : `ID:${id}`
  })
  currentView.value.advisor_names = advisorNames
  viewDialogVisible.value = true
}

async function handleCopy(row) {
  isEdit.value = false
  isCopy.value = true
  Object.assign(form, { ...row, id: null, plan_name: row.plan_name + ' (副本)', is_published: false })
  selectAllAdvisors.value = false
  dialogVisible.value = true
}

function resetForm() {
  Object.assign(form, {
    id: null,
    plan_name: '',
    type: 'mobile',
    year: dayjs().format('YYYY'),
    start_date: '',
    end_date: '',
    quota: 10,
    advisor_ids: [],
    description: ''
  })
  selectAllAdvisors.value = false
}

function handleSelectAll(val) {
  if (val) {
    form.advisor_ids = advisors.value.map(a => a.id)
  } else {
    form.advisor_ids = []
  }
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        if (isEdit.value) {
          await adminAPI.updateRecruitmentPlan(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await adminAPI.createRecruitmentPlan(form)
          ElMessage.success('创建成功')
        }
        dialogVisible.value = false
        loadPlans()
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '操作失败')
      }
    }
  })
}

async function handlePublish(row) {
  await ElMessageBox.confirm(`确定要发布招录计划"${row.plan_name}"吗？发布后将显示在招录门户上。`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.publishRecruitmentPlan(row.id)
    ElMessage.success('发布成功')
    loadPlans()
  } catch (error) {
    ElMessage.error('发布失败')
  }
}

async function handleDelete(row) {
  await ElMessageBox.confirm(`确定要删除招录计划"${row.plan_name}"吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.deleteRecruitmentPlan(row.id)
    ElMessage.success('删除成功')
    loadPlans()
  } catch (error) {
    ElMessage.error('删除失败')
  }
}

function formatDate(date) {
  return dayjs(date).format('YYYY-MM-DD')
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}
</script>
