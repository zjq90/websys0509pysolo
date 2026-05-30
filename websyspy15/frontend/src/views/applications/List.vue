<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">申请管理</div>
      <el-button v-if="isPostdoc" type="primary" @click="goToCreate">
        <el-icon><Plus /></el-icon>
        提交申请
      </el-button>
    </div>
    
    <div class="card">
      <div class="search-bar">
        <el-select
          v-model="searchParams.workflow_type_id"
          placeholder="申请类型"
          clearable
          style="width: 180px"
        >
          <el-option
            v-for="type in workflowTypes"
            :key="type.id"
            :label="type.name"
            :value="type.id"
          />
        </el-select>
        
        <el-select
          v-model="searchParams.status"
          placeholder="状态"
          clearable
          style="width: 180px"
        >
          <el-option label="待提交" value="pending" />
          <el-option label="审批中" value="in_progress" />
          <el-option label="已通过" value="approved" />
          <el-option label="已拒绝" value="rejected" />
        </el-select>
        
        <el-button type="primary" @click="loadData">
          <el-icon><Search /></el-icon>
          搜索
        </el-button>
        
        <el-button @click="resetSearch">
          <el-icon><Refresh /></el-icon>
          重置
        </el-button>
      </div>
      
      <el-table :data="tableData" v-loading="loading" stripe>
        <el-table-column prop="title" label="申请名称" min-width="200" />
        <el-table-column prop="workflow_type.name" label="类型" width="140" />
        <el-table-column v-if="isAdmin" prop="applicant.full_name" label="申请人" width="120" />
        <el-table-column v-if="isAdmin" prop="applicant.department" label="科室" width="160" />
        <el-table-column label="审批进度" width="120">
          <template #default="{ row }">
            <el-progress
              :percentage="Math.round((row.current_step - 1) / row.total_steps * 100)"
              :status="row.status === 'rejected' ? 'exception' : row.status === 'approved' ? 'success' : ''"
            />
          </template>
        </el-table-column>
        <el-table-column label="当前步骤" width="100">
          <template #default="{ row }">
            {{ row.current_step }} / {{ row.total_steps }}
          </template>
        </el-table-column>
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <span :class="['status-tag', `status-${row.status}`]">
              {{ statusText[row.status] }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="application_time" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.application_time) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewDetail(row)">查看</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { workflowApi } from '@/api'

const router = useRouter()
const userStore = useUserStore()

const isAdmin = computed(() => userStore.isAdmin)
const isPostdoc = computed(() => userStore.isPostdoc)

const loading = ref(false)
const tableData = ref([])
const workflowTypes = ref([])

const searchParams = reactive({
  workflow_type_id: null,
  status: ''
})

const statusText = {
  pending: '待提交',
  in_progress: '审批中',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

async function loadWorkflowTypes() {
  try {
    workflowTypes.value = await workflowApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadData() {
  loading.value = true
  try {
    tableData.value = await workflowApi.getApplications(searchParams)
  } catch (error) {
    console.error('Load data error:', error)
  } finally {
    loading.value = false
  }
}

function resetSearch() {
  searchParams.workflow_type_id = null
  searchParams.status = ''
  loadData()
}

function goToCreate() {
  router.push('/applications/create')
}

function viewDetail(row) {
  router.push(`/applications/detail/${row.id}`)
}

onMounted(() => {
  loadWorkflowTypes()
  loadData()
})
</script>
