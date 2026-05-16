
<template>
  <div class="operation-logs">
    <el-card>
      <template #header>
        <span>操作日志</span>
      </template>
      
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="操作人">
          <el-input v-model="searchForm.operator_name" placeholder="操作人姓名" clearable style="width: 180px" />
        </el-form-item>
        <el-form-item label="操作类型">
          <el-select v-model="searchForm.operation_type" placeholder="全部" clearable style="width: 150px">
            <el-option label="登录" value="登录" />
            <el-option label="新增" value="新增" />
            <el-option label="修改" value="修改" />
            <el-option label="删除" value="删除" />
            <el-option label="导入" value="导入" />
            <el-option label="导出" value="导出" />
          </el-select>
        </el-form-item>
        <el-form-item label="关键词">
          <el-input v-model="searchForm.keyword" placeholder="操作关键词" clearable style="width: 180px" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadLogs">查询</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="tableData" border stripe style="width: 100%" v-loading="loading">
        <el-table-column prop="operator_name" label="操作人" width="120" />
        <el-table-column prop="operator_employee_id" label="工号" width="120" />
        <el-table-column prop="operator_department" label="院系" width="150" />
        <el-table-column prop="operation_type" label="操作类型" width="100">
          <template #default="{ row }">
            <el-tag :type="getTypeTagType(row.operation_type)" size="small">
              {{ row.operation_type }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="operation_keyword" label="操作关键词" min-width="200" />
        <el-table-column prop="ip_address" label="IP地址" width="140" />
        <el-table-column prop="login_location" label="登录地点" width="120" />
        <el-table-column prop="operation_time" label="操作时间" width="180" />
      </el-table>
      
      <el-pagination
        v-model:current-page="searchForm.page"
        v-model:page-size="searchForm.page_size"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="loadLogs"
        @current-change="loadLogs"
        style="margin-top: 20px; justify-content: flex-end"
      />
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import request from '@/utils/request'

const loading = ref(false)
const total = ref(0)
const tableData = ref([])

const searchForm = reactive({
  operator_name: '',
  operation_type: '',
  keyword: '',
  page: 1,
  page_size: 20
})

const getTypeTagType = (type) => {
  const typeMap = {
    '登录': 'info',
    '新增': 'success',
    '修改': 'warning',
    '删除': 'danger',
    '导入': 'primary',
    '导出': 'primary'
  }
  return typeMap[type] || 'info'
}

const loadLogs = async () => {
  loading.value = true
  try {
    const res = await request({
      url: '/operation-logs',
      method: 'get',
      params: searchForm
    })
    tableData.value = res.data?.data || []
    total.value = res.data?.total || 0
  } catch (error) {
    console.error('加载操作日志失败:', error)
  } finally {
    loading.value = false
  }
}

const resetSearch = () => {
  searchForm.operator_name = ''
  searchForm.operation_type = ''
  searchForm.keyword = ''
  searchForm.page = 1
  loadLogs()
}

onMounted(() => {
  loadLogs()
})
</script>

<style scoped lang="scss">
.search-form {
  margin-bottom: 20px;
}
</style>
