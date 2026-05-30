<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">流程配置</div>
      <el-button type="primary" @click="goToCreate">
        <el-icon><Plus /></el-icon>
        创建流程
      </el-button>
    </div>
    
    <div class="card">
      <div class="search-bar">
        <el-select
          v-model="searchParams.workflow_type_id"
          placeholder="流程类型"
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
        <el-table-column prop="name" label="流程名称" min-width="200" />
        <el-table-column prop="workflow_type.name" label="流程类型" width="160" />
        <el-table-column label="步骤数" width="100">
          <template #default="{ row }">
            {{ row.steps?.length || 0 }}
          </template>
        </el-table-column>
        <el-table-column label="是否默认" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.is_default" type="success">默认</el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'info'">
              {{ row.is_active ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="editWorkflow(row)">编辑</el-button>
            <el-button
              :type="row.is_active ? 'warning' : 'success'"
              link
              @click="toggleStatus(row)"
            >
              {{ row.is_active ? '禁用' : '启用' }}
            </el-button>
            <el-button type="danger" link @click="deleteWorkflow(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import dayjs from 'dayjs'
import { workflowApi } from '@/api'

const router = useRouter()

const loading = ref(false)
const tableData = ref([])
const workflowTypes = ref([])

const searchParams = reactive({
  workflow_type_id: null
})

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
    tableData.value = await workflowApi.getList(searchParams)
  } catch (error) {
    console.error('Load data error:', error)
  } finally {
    loading.value = false
  }
}

function resetSearch() {
  searchParams.workflow_type_id = null
  loadData()
}

function goToCreate() {
  router.push('/workflows/create')
}

function editWorkflow(row) {
  router.push(`/workflows/edit/${row.id}`)
}

async function toggleStatus(row) {
  try {
    await workflowApi.update(row.id, { is_active: !row.is_active })
    ElMessage.success(row.is_active ? '已禁用' : '已启用')
    loadData()
  } catch (error) {
    console.error('Toggle status error:', error)
  }
}

async function deleteWorkflow(row) {
  try {
    await ElMessageBox.confirm(
      '确定要删除该流程吗？',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await workflowApi.delete(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('Delete error:', error)
    }
  }
}

onMounted(() => {
  loadWorkflowTypes()
  loadData()
})
</script>
