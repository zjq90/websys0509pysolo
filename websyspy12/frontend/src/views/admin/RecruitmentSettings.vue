<template>
  <div class="container">
    <div class="page-header">
      <h2>招录设置</h2>
    </div>
    
    <div class="page-content">
      <div class="filter-bar">
        <el-select v-model="filters.status" placeholder="状态" clearable style="width: 150px;">
          <el-option label="开放中" value="open" />
          <el-option label="已关闭" value="closed" />
          <el-option label="未开始" value="upcoming" />
        </el-select>
        <el-button type="primary" @click="loadSettings">查询</el-button>
        <el-button type="primary" @click="openCreateDialog">
          <el-icon><Plus /></el-icon>
          新增设置
        </el-button>
      </div>

      <el-table :data="settings" v-loading="loading" border>
        <el-table-column prop="year" label="招录年份" width="100" />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
              {{ row.type === 'mobile' ? '流动站' : '工作站' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="申请时间段">
          <template #default="{ row }">
            {{ formatDate(row.application_start) }} 至 {{ formatDate(row.application_end) }}
          </template>
        </el-table-column>
        <el-table-column label="开放时间">
          <template #default="{ row }">
            {{ formatDate(row.open_start) }} 至 {{ formatDate(row.open_end) }}
          </template>
        </el-table-column>
        <el-table-column prop="is_open" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getSettingStatus(row).type">{{ getSettingStatus(row).text }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="openEditDialog(row)">编辑</el-button>
            <el-button size="small" type="danger" link @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑招录设置' : '新增招录设置'" width="600px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
        <el-form-item label="招录年份" prop="year">
          <el-date-picker v-model="form.year" type="year" value-format="YYYY" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="招录类型" prop="type">
          <el-select v-model="form.type" style="width: 100%;">
            <el-option label="流动站" value="mobile" />
            <el-option label="工作站" value="workstation" />
          </el-select>
        </el-form-item>
        <el-form-item label="申请开始时间" prop="application_start">
          <el-date-picker v-model="form.application_start" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="申请结束时间" prop="application_end">
          <el-date-picker v-model="form.application_end" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="开放开始时间" prop="open_start">
          <el-date-picker v-model="form.open_start" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="开放结束时间" prop="open_end">
          <el-date-picker v-model="form.open_end" type="datetime" value-format="YYYY-MM-DD HH:mm:ss" style="width: 100%;" />
        </el-form-item>
        <el-form-item label="状态设置">
          <el-switch v-model="form.is_open" active-text="开放" inactive-text="关闭" />
        </el-form-item>
        <el-form-item label="备注" prop="remarks">
          <el-input v-model="form.remarks" type="textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminAPI } from '@/api'
import { Plus } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const loading = ref(false)
const settings = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const formRef = ref(null)

const filters = reactive({
  status: ''
})

const form = reactive({
  id: null,
  year: dayjs().format('YYYY'),
  type: 'mobile',
  application_start: '',
  application_end: '',
  open_start: '',
  open_end: '',
  is_open: false,
  remarks: ''
})

const rules = {
  year: [{ required: true, message: '请选择招录年份', trigger: 'change' }],
  type: [{ required: true, message: '请选择招录类型', trigger: 'change' }],
  application_start: [{ required: true, message: '请选择申请开始时间', trigger: 'change' }],
  application_end: [{ required: true, message: '请选择申请结束时间', trigger: 'change' }],
  open_start: [{ required: true, message: '请选择开放开始时间', trigger: 'change' }],
  open_end: [{ required: true, message: '请选择开放结束时间', trigger: 'change' }]
}

onMounted(() => {
  loadSettings()
})

async function loadSettings() {
  loading.value = true
  try {
    const params = {}
    if (filters.status) {
      if (filters.status === 'open') params.is_open = true
    }
    const data = await adminAPI.getRecruitmentSettings(params)
    if (filters.status === 'closed') {
      settings.value = data.filter(s => !s.is_open)
    } else if (filters.status === 'upcoming') {
      const now = dayjs()
      settings.value = data.filter(s => dayjs(s.open_start).isAfter(now))
    } else {
      settings.value = data
    }
  } catch (error) {
    ElMessage.error('加载招录设置失败')
  } finally {
    loading.value = false
  }
}

function openCreateDialog() {
  isEdit.value = false
  Object.assign(form, {
    id: null,
    year: dayjs().format('YYYY'),
    type: 'mobile',
    application_start: '',
    application_end: '',
    open_start: '',
    open_end: '',
    is_open: false,
    remarks: ''
  })
  dialogVisible.value = true
}

function openEditDialog(row) {
  isEdit.value = true
  Object.assign(form, { ...row })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        if (isEdit.value) {
          await adminAPI.updateRecruitmentSetting(form.id, form)
          ElMessage.success('更新成功')
        } else {
          await adminAPI.createRecruitmentSetting(form)
          ElMessage.success('创建成功')
        }
        dialogVisible.value = false
        loadSettings()
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '操作失败')
      }
    }
  })
}

async function handleDelete(row) {
  await ElMessageBox.confirm(`确定要删除该招录设置吗？`, '提示', {
    type: 'warning'
  })
  try {
    await adminAPI.deleteRecruitmentSetting(row.id)
    ElMessage.success('删除成功')
    loadSettings()
  } catch (error) {
    ElMessage.error('删除失败')
  }
}

function getSettingStatus(row) {
  const now = dayjs()
  if (!row.is_open) {
    return { type: 'info', text: '已关闭' }
  }
  if (dayjs(row.open_start).isAfter(now)) {
    return { type: 'warning', text: '未开始' }
  }
  if (dayjs(row.open_end).isBefore(now)) {
    return { type: 'info', text: '已结束' }
  }
  return { type: 'success', text: '开放中' }
}

function formatDate(date) {
  return dayjs(date).format('YYYY-MM-DD')
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}
</script>
