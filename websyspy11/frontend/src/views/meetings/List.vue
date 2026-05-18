<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">会议管理</h2>
      <el-button type="primary" @click="goToCreate">
        <el-icon><Plus /></el-icon>
        新建会议
      </el-button>
    </div>
    
    <el-card class="mb-20">
      <el-form :inline="true" :model="filters">
        <el-form-item label="开始日期">
          <el-date-picker v-model="filters.start_date" type="date" placeholder="选择开始日期" />
        </el-form-item>
        <el-form-item label="结束日期">
          <el-date-picker v-model="filters.end_date" type="date" placeholder="选择结束日期" />
        </el-form-item>
        <el-form-item label="关键词">
          <el-input v-model="filters.keyword" placeholder="会议名称/地点" clearable />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadMeetings">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card>
      <el-table :data="meetings" stripe v-loading="loading">
        <el-table-column prop="name" label="会议名称" min-width="150" />
        <el-table-column prop="location" label="会议地点" min-width="120" />
        <el-table-column prop="start_time" label="开始时间" min-width="160">
          <template #default="{ row }">
            {{ formatDateTime(row.start_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="end_time" label="结束时间" min-width="160">
          <template #default="{ row }">
            {{ formatDateTime(row.end_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="late_minutes" label="迟到时间" width="100">
          <template #default="{ row }">
            {{ row.late_minutes }}分钟
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getMeetingStatus(row).type" size="small">
              {{ getMeetingStatus(row).text }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="goToDetail(row.id)">查看</el-button>
            <el-button size="small" type="primary" @click="generateQR(row.id)">生成二维码</el-button>
            <el-button size="small" type="danger" @click="deleteMeeting(row.id)">删除</el-button>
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
        @size-change="loadMeetings"
        @current-change="loadMeetings"
      />
    </el-card>
    
    <el-dialog v-model="qrDialogVisible" title="会议二维码" width="400">
      <div v-if="qrCodeUrl" class="qr-code-container">
        <el-image :src="qrCodeUrl" fit="contain" />
        <p class="qr-tip">扫描二维码进行打卡</p>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

const router = useRouter()

const loading = ref(false)
const meetings = ref([])
const qrDialogVisible = ref(false)
const qrCodeUrl = ref('')

const filters = ref({
  start_date: null,
  end_date: null,
  keyword: ''
})

const pagination = ref({
  page: 1,
  page_size: 20,
  total: 0
})

const formatDateTime = (dateTimeStr) => {
  if (!dateTimeStr) return ''
  return dateTimeStr.replace('T', ' ').substring(0, 16)
}

const getMeetingStatus = (meeting) => {
  const now = new Date()
  const start = new Date(meeting.start_time)
  const end = new Date(meeting.end_time)
  
  if (now < start) return { type: 'info', text: '未开始' }
  if (now > end) return { type: 'info', text: '已结束' }
  return { type: 'success', text: '进行中' }
}

const loadMeetings = async () => {
  loading.value = true
  try {
    const params = {
      page: pagination.value.page,
      page_size: pagination.value.page_size
    }
    if (filters.value.start_date) params.start_date = filters.value.start_date
    if (filters.value.end_date) params.end_date = filters.value.end_date
    if (filters.value.keyword) params.keyword = filters.value.keyword
    
    const res = await api.get('/meetings', { params })
    meetings.value = res.meetings || []
    pagination.value.total = res.total || 0
  } catch (error) {
    ElMessage.error('加载会议列表失败')
  } finally {
    loading.value = false
  }
}

const resetFilters = () => {
  filters.value = {
    start_date: null,
    end_date: null,
    keyword: ''
  }
  pagination.value.page = 1
  loadMeetings()
}

const goToCreate = () => {
  router.push('/meetings/create')
}

const goToDetail = (id) => {
  router.push(`/meetings/${id}`)
}

const generateQR = async (id) => {
  try {
    const res = await api.post(`/meetings/${id}/generate-qr`)
    qrCodeUrl.value = `http://localhost:8000${res.qr_url}`
    qrDialogVisible.value = true
    ElMessage.success('二维码生成成功')
  } catch (error) {
    ElMessage.error('生成二维码失败')
  }
}

const deleteMeeting = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该会议吗？', '提示', {
      type: 'warning'
    })
    await api.delete(`/meetings/${id}`)
    ElMessage.success('删除成功')
    loadMeetings()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  loadMeetings()
})
</script>

<style scoped>
.qr-code-container {
  text-align: center;
  
  .el-image {
    width: 250px;
    height: 250px;
  }
  
  .qr-tip {
    margin-top: 15px;
    color: #606266;
    font-size: 14px;
  }
}
</style>
