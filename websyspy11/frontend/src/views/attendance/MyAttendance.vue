<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">我的考勤</h2>
    </div>
    
    <el-card class="mb-20">
      <el-form :inline="true" :model="filters">
        <el-form-item label="开始日期">
          <el-date-picker v-model="filters.start_date" type="date" placeholder="选择开始日期" />
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker v-model="filters.end_date" type="date" placeholder="选择结束日期" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filters.status" placeholder="选择状态" clearable>
            <el-option label="正常" value="正常" />
            <el-option label="迟到" value="迟到" />
            <el-option label="早退" value="早退" />
            <el-option label="缺勤" value="缺勤" />
            <el-option label="请假" value="请假" />
            <el-option label="未打卡" value="未打卡" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadAttendance">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card>
      <el-table :data="records" stripe v-loading="loading">
        <el-table-column prop="meeting_name" label="会议名称" min-width="150" />
        <el-table-column prop="meeting_location" label="会议地点" min-width="120" />
        <el-table-column prop="checkin_time" label="打卡时间" min-width="160">
          <template #default="{ row }">
            {{ formatDateTime(row.checkin_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="checkin_method" label="打卡方式" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.checkin_method" size="small">
              {{ row.checkin_method }}
            </el-tag>
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)" size="small">
              {{ row.status || '未打卡' }}
            </el-tag>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.page_size"
        :total="pagination.total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        class="mt-20"
        @size-change="loadAttendance"
        @current-change="loadAttendance"
      />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

const loading = ref(false)
const records = ref([])

const filters = ref({
  start_date: null,
  end_date: null,
  status: ''
})

const pagination = ref({
  page: 1,
  page_size: 20,
  total: 0
})

const formatDateTime = (dateTimeStr) => {
  if (!dateTimeStr) return '-'
  return dateTimeStr.replace('T', ' ').substring(0, 16)
}

const getStatusType = (status) => {
  const typeMap = {
    '正常': 'success',
    '迟到': 'warning',
    '早退': 'info',
    '缺勤': 'danger',
    '请假': 'primary'
  }
  return typeMap[status] || 'info'
}

const loadAttendance = async () => {
  loading.value = true
  try {
    const params = {
      page: pagination.value.page,
      page_size: pagination.value.page_size
    }
    if (filters.value.start_date) params.start_date = filters.value.start_date
    if (filters.value.end_date) params.end_date = filters.value.end_date
    if (filters.value.status) params.status = filters.value.status
    
    const res = await api.get('/attendance/my-attendance', { params })
    records.value = res.records || []
    pagination.value.total = res.total || 0
  } catch (error) {
    ElMessage.error('加载考勤记录失败')
  } finally {
    loading.value = false
  }
}

const resetFilters = () => {
  filters.value = {
    start_date: null,
    end_date: null,
    status: ''
  }
  pagination.value.page = 1
  loadAttendance()
}

onMounted(() => {
  loadAttendance()
})
</script>
