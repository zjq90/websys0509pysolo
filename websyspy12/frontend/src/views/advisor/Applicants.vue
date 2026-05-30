<template>
  <div class="page-container">
    <div class="page-header">
      <h2>我的申请人</h2>
    </div>

    <el-card>
      <div class="filter-section">
        <el-row :gutter="20">
          <el-col :span="6">
            <el-select v-model="filters.status" placeholder="状态" clearable>
              <el-option label="资料初审" value="资料初审" />
              <el-option label="导师面试" value="导师面试" />
              <el-option label="学院审核" value="学院管理员审核" />
              <el-option label="预录用" value="预录用" />
              <el-option label="已录取" value="已录取" />
              <el-option label="已拒绝" value="已拒绝" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-select v-model="filters.year" placeholder="年份" clearable>
              <el-option v-for="year in years" :key="year" :label="year" :value="year" />
            </el-select>
          </el-col>
          <el-col :span="6">
            <el-input v-model="filters.keyword" placeholder="姓名/学号" clearable />
          </el-col>
          <el-col :span="6">
            <el-button type="primary" @click="loadApplicants">查询</el-button>
            <el-button @click="resetFilters">重置</el-button>
          </el-col>
        </el-row>
      </div>

      <el-table :data="applicants" stripe border>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="student_name" label="学生姓名" />
        <el-table-column prop="student_id" label="学号" />
        <el-table-column prop="plan_name" label="招录计划" />
        <el-table-column prop="year" label="年份" />
        <el-table-column prop="current_stage" label="当前阶段">
          <template #default="{ row }">
            <el-tag :type="getStageType(row.current_stage)">{{ row.current_stage }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="180" />
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row)">查看详情</el-button>
            <el-button
              v-if="row.current_stage === '导师面试'"
              type="success"
              size="small"
              @click="approveInterview(row)"
            >面试通过</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="detailVisible" title="申请详情" width="800px">
      <el-descriptions v-if="currentApplicant" :column="2" border>
        <el-descriptions-item label="学生姓名">{{ currentApplicant.student_name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ currentApplicant.student_id }}</el-descriptions-item>
        <el-descriptions-item label="招录计划">{{ currentApplicant.plan_name }}</el-descriptions-item>
        <el-descriptions-item label="年份">{{ currentApplicant.year }}</el-descriptions-item>
        <el-descriptions-item label="当前阶段">
          <el-tag :type="getStageType(currentApplicant.current_stage)">
            {{ currentApplicant.current_stage }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="申请时间">{{ currentApplicant.created_at }}</el-descriptions-item>
        <el-descriptions-item label="个人简介" :span="2">{{ currentApplicant.basic_info }}</el-descriptions-item>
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
import { advisorApi } from '@/api'

const applicants = ref([])
const years = ref([2024, 2025, 2026])
const filters = ref({
  status: null,
  year: null,
  keyword: ''
})
const detailVisible = ref(false)
const currentApplicant = ref(null)

const loadApplicants = async () => {
  try {
    const res = await advisorApi.getApplicants(filters.value)
    applicants.value = res.data || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const resetFilters = () => {
  filters.value = {
    status: null,
    year: null,
    keyword: ''
  }
  loadApplicants()
}

const getStageType = (stage) => {
  const types = {
    '资料初审': 'info',
    '导师面试': 'warning',
    '学院管理员审核': 'primary',
    '预录用': 'success',
    '已录取': 'success',
    '已拒绝': 'danger'
  }
  return types[stage] || 'info'
}

const viewDetail = (row) => {
  currentApplicant.value = row
  detailVisible.value = true
}

const approveInterview = async (row) => {
  try {
    await ElMessageBox.confirm('确认该学生面试通过？', '提示')
    await advisorApi.approveInterview(row.id)
    ElMessage.success('操作成功')
    loadApplicants()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

onMounted(() => {
  loadApplicants()
})
</script>
