<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">考勤管理</h2>
    </div>
    
    <el-card>
      <el-form :inline="true" :model="filters" class="filter-form">
        <el-form-item label="会议">
          <el-select v-model="filters.meeting_id" placeholder="全部会议" clearable style="width: 250px;">
            <el-option
              v-for="meeting in meetings"
              :key="meeting.id"
              :label="meeting.name"
              :value="meeting.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="学生">
          <el-input v-model="filters.keyword" placeholder="姓名/学号" clearable style="width: 200px;" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filters.status" placeholder="全部" clearable style="width: 150px;">
            <el-option label="正常" value="正常" />
            <el-option label="迟到" value="迟到" />
            <el-option label="缺勤" value="缺勤" />
            <el-option label="请假" value="请假" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchAttendance" :icon="Search">搜索</el-button>
          <el-button @click="exportData" :icon="Download">导出</el-button>
          <el-button @click="resetFilters" :icon="Refresh">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="attendanceList" stripe v-loading="loading">
        <el-table-column prop="meeting_name" label="会议名称" min-width="200" show-overflow-tooltip />
        <el-table-column prop="user_name" label="姓名" width="120" />
        <el-table-column prop="student_id" label="学号" width="150" />
        <el-table-column prop="department" label="科室" width="150" />
        <el-table-column prop="checkin_time" label="打卡时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.checkin_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)" size="small">
              {{ row.status || '未打卡' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="checkin_method" label="打卡方式" width="120" />
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end;"
        @size-change="fetchAttendance"
        @current-change="fetchAttendance"
      />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Search, Download, Refresh } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

const attendanceList = ref([])
const meetings = ref([])
const loading = ref(false)

const filters = ref({
  meeting_id: '',
  keyword: '',
  status: ''
})

const pagination = ref({
  page: 1,
  pageSize: 20,
  total: 0
})

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString('zh-CN')
}

const getStatusType = (status) => {
  const types = { '正常': 'success', '迟到': 'warning', '缺勤': 'danger', '请假': 'info' }
  return types[status] || 'info'
}

const fetchMeetings = async () => {
  try {
    const res = await api.get('/meetings', { params: { page_size: 100 } })
    meetings.value = res.data.meetings || res.data || []
  } catch (e) {
    console.error(e)
  }
}

const fetchAttendance = async () => {
  loading.value = true
  try {
    const res = await api.get('/attendance/records', {
      params: {
        page: pagination.value.page,
        page_size: pagination.value.pageSize,
        meeting_id: filters.value.meeting_id || undefined,
        keyword: filters.value.keyword,
        status: filters.value.status
      }
    })
    attendanceList.value = res.data.records || res.data || []
    pagination.value.total = res.data.total || attendanceList.value.length
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const exportData = async () => {
  try {
    const res = await api.get('/statistics/export', {
      params: {
        meeting_id: filters.value.meeting_id || undefined,
        export_format: 'excel'
      },
      responseType: 'blob'
    })
    
    const url = window.URL.createObjectURL(new Blob([res.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `考勤记录_${new Date().toISOString().slice(0, 10)}.xlsx`)
    document.body.appendChild(link)
    link.click()
    link.remove()
    window.URL.revokeObjectURL(url)
    
    ElMessage.success('导出成功')
  } catch (e) {
    ElMessage.error('导出失败')
  }
}

const resetFilters = () => {
  filters.value = { meeting_id: '', keyword: '', status: '' }
  fetchAttendance()
}

onMounted(() => {
  fetchMeetings()
  fetchAttendance()
})
</script>
