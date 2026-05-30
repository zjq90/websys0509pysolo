<template>
  <div class="page-container">
    <div class="page-header">
      <h2>导师库管理</h2>
    </div>

    <el-card>
      <div class="filter-section">
        <el-row :gutter="20">
          <el-col :span="5">
            <el-input v-model="filters.keyword" placeholder="工号/姓名" clearable />
          </el-col>
          <el-col :span="5">
            <el-select v-model="filters.department" placeholder="科室" clearable>
              <el-option v-for="d in departments" :key="d" :label="d" :value="d" />
            </el-select>
          </el-col>
          <el-col :span="5">
            <el-select v-model="filters.discipline" placeholder="学科" clearable>
              <el-option v-for="d in disciplines" :key="d" :label="d" :value="d" />
            </el-select>
          </el-col>
          <el-col :span="5">
            <el-select v-model="filters.recruitment_status" placeholder="招录状态" clearable>
              <el-option label="招录中" value="active" />
              <el-option label="暂停招录" value="suspended" />
              <el-option label="未招录" value="inactive" />
            </el-select>
          </el-col>
          <el-col :span="4">
            <el-button type="primary" @click="loadAdvisors">查询</el-button>
            <el-button @click="resetFilters">重置</el-button>
          </el-col>
        </el-row>
      </div>

      <el-table :data="advisors" stripe border>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="real_name" label="导师姓名" />
        <el-table-column prop="employee_id" label="工号" />
        <el-table-column prop="department" label="科室" />
        <el-table-column prop="discipline" label="学科" />
        <el-table-column prop="research_area" label="研究方向" />
        <el-table-column prop="mobile_station" label="流动站" />
        <el-table-column prop="title_level" label="职称级别" />
        <el-table-column prop="recruitment_status" label="招录状态">
          <template #default="{ row }">
            <el-tag :type="getRecruitmentStatusType(row.recruitment_status)">
              {{ getRecruitmentStatusText(row.recruitment_status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="250">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewDetail(row)">查看</el-button>
            <el-button type="warning" size="small" @click="editStatus(row)">设置状态</el-button>
            <el-button type="danger" size="small" @click="removeFromLibrary(row)">移出库</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="statusDialogVisible" title="设置招录状态" width="400px">
      <el-form :model="statusForm" label-width="100px">
        <el-form-item label="招录状态">
          <el-select v-model="statusForm.recruitment_status" placeholder="请选择状态">
            <el-option label="招录中" value="active" />
            <el-option label="暂停招录" value="suspended" />
            <el-option label="未招录" value="inactive" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="statusDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveStatus">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { adminApi } from '@/api'

const advisors = ref([])
const departments = ref([])
const disciplines = ref([])
const filters = ref({
  keyword: '',
  department: null,
  discipline: null,
  recruitment_status: null
})
const statusDialogVisible = ref(false)
const statusForm = ref({
  id: null,
  recruitment_status: ''
})

const loadAdvisors = async () => {
  try {
    const res = await adminApi.getAdvisorLibrary(filters.value)
    advisors.value = res.data || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const loadFilters = async () => {
  try {
    departments.value = ['计算机科学与技术系', '电子工程系', '数学系', '物理系']
    disciplines.value = ['计算机科学与技术', '软件工程', '人工智能', '电子信息']
  } catch (error) {
    console.error(error)
  }
}

const resetFilters = () => {
  filters.value = {
    keyword: '',
    department: null,
    discipline: null,
    recruitment_status: null
  }
  loadAdvisors()
}

const getRecruitmentStatusType = (status) => {
  const types = {
    active: 'success',
    suspended: 'warning',
    inactive: 'info'
  }
  return types[status] || 'info'
}

const getRecruitmentStatusText = (status) => {
  const texts = {
    active: '招录中',
    suspended: '暂停招录',
    inactive: '未招录'
  }
  return texts[status] || status
}

const viewDetail = (row) => {
  ElMessage.info('查看详情功能开发中')
}

const editStatus = (row) => {
  statusForm.value = {
    id: row.id,
    recruitment_status: row.recruitment_status
  }
  statusDialogVisible.value = true
}

const saveStatus = async () => {
  try {
    await adminApi.updateAdvisorRecruitmentStatus(statusForm.value.id, {
      recruitment_status: statusForm.value.recruitment_status
    })
    ElMessage.success('操作成功')
    statusDialogVisible.value = false
    loadAdvisors()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

const removeFromLibrary = async (row) => {
  try {
    await ElMessageBox.confirm('确认将该导师移出导师库？', '提示', { type: 'warning' })
    await adminApi.removeFromAdvisorLibrary(row.id)
    ElMessage.success('操作成功')
    loadAdvisors()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

onMounted(() => {
  loadFilters()
  loadAdvisors()
})
</script>
