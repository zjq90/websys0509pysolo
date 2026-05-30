<template>
  <div class="page-container">
    <div class="page-header">
      <h2>招录申请</h2>
      <el-button type="primary" @click="openDialog()">新增申请</el-button>
    </div>

    <el-card>
      <div class="filter-section">
        <el-row :gutter="20">
          <el-col :span="6">
            <el-select v-model="filters.type" placeholder="招录类型" clearable>
              <el-option label="流动站" value="mobile" />
              <el-option label="工作站" value="workstation" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-select v-model="filters.status" placeholder="状态" clearable>
              <el-option label="待审批" value="pending" />
              <el-option label="已通过" value="approved" />
              <el-option label="未通过" value="rejected" />
              <el-option label="已退回" value="returned" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-select v-model="filters.year" placeholder="年份" clearable>
              <el-option v-for="year in years" :key="year" :label="year" :value="year" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-button type="primary" @click="loadRecruitments">查询</el-button>
            <el-button @click="resetFilters">重置</el-button>
          </el-col>
        </el-row>
      </div>

      <el-table :data="recruitments" stripe border>
        <el-table-column prop="id" label="ID" width="80" />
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
        <el-table-column prop="created_at" label="申请时间" width="180" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button
              v-if="row.status === 'returned'"
              type="warning"
              size="small"
              @click="openDialog(row)"
            >重新提交</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑招录申请' : '新增招录申请'" width="700px">
      <el-form :model="form" label-width="120px">
        <el-form-item label="招录类型">
          <el-select v-model="form.type" placeholder="请选择招录类型">
            <el-option label="流动站" value="mobile" />
            <el-option label="工作站" value="workstation" />
          </el-select>
        </el-form-item>
        <el-form-item label="年份">
          <el-select v-model="form.year" placeholder="请选择年份">
            <el-option v-for="year in years" :key="year" :label="year" :value="year" />
          </el-select>
        </el-form-item>
        <el-form-item label="拟招名额">
          <el-input-number v-model="form.planned_quota" :min="1" :max="10" />
        </el-form-item>
        <el-form-item label="科研项目">
          <el-input
            v-model="form.research_projects"
            type="textarea"
            :rows="3"
            placeholder="请输入承担或参与的科研项目和课题"
          />
        </el-form-item>
        <el-form-item label="招录要求">
          <el-input
            v-model="form.recruitment_requirements"
            type="textarea"
            :rows="3"
            placeholder="请输入招录要求"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveRecruitment">提交</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="招录申请详情" width="700px">
      <el-descriptions v-if="currentRecruitment" :column="2" border>
        <el-descriptions-item label="招录类型">
          {{ currentRecruitment.type === 'mobile' ? '流动站' : '工作站' }}
        </el-descriptions-item>
        <el-descriptions-item label="年份">{{ currentRecruitment.year }}</el-descriptions-item>
        <el-descriptions-item label="拟招名额">{{ currentRecruitment.planned_quota }}</el-descriptions-item>
        <el-descriptions-item label="状态">
          <el-tag :type="getStatusType(currentRecruitment.status)">
            {{ getStatusText(currentRecruitment.status) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="科研项目" :span="2">
          {{ currentRecruitment.research_projects }}
        </el-descriptions-item>
        <el-descriptions-item label="招录要求" :span="2">
          {{ currentRecruitment.recruitment_requirements }}
        </el-descriptions-item>
        <el-descriptions-item v-if="currentRecruitment.reject_reason" label="退回/拒绝原因" :span="2">
          {{ currentRecruitment.reject_reason }}
        </el-descriptions-item>
      </el-descriptions>
      <template #footer>
        <el-button @click="detailVisible = false">关闭</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { advisorApi } from '@/api'

const recruitments = ref([])
const years = ref([2024, 2025, 2026])
const filters = ref({
  type: null,
  status: null,
  year: null
})
const dialogVisible = ref(false)
const detailVisible = ref(false)
const isEdit = ref(false)
const currentRecruitment = ref(null)
const form = ref({
  id: null,
  type: 'mobile',
  year: 2025,
  planned_quota: 1,
  research_projects: '',
  recruitment_requirements: ''
})

const loadRecruitments = async () => {
  try {
    const res = await advisorApi.getRecruitments(filters.value)
    recruitments.value = res.data || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const resetFilters = () => {
  filters.value = {
    type: null,
    status: null,
    year: null
  }
  loadRecruitments()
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

const openDialog = (row = null) => {
  if (row) {
    isEdit.value = true
    form.value = { ...row }
  } else {
    isEdit.value = false
    form.value = {
      id: null,
      type: 'mobile',
      year: 2025,
      planned_quota: 1,
      research_projects: '',
      recruitment_requirements: ''
    }
  }
  dialogVisible.value = true
}

const viewDetail = (row) => {
  currentRecruitment.value = row
  detailVisible.value = true
}

const saveRecruitment = async () => {
  try {
    if (isEdit.value) {
      await advisorApi.updateRecruitment(form.value.id, form.value)
      ElMessage.success('更新成功')
    } else {
      await advisorApi.createRecruitment(form.value)
      ElMessage.success('提交成功')
    }
    dialogVisible.value = false
    loadRecruitments()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

onMounted(() => {
  loadRecruitments()
})
</script>
