<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">会议详情</h2>
      <el-button @click="goBack">返回列表</el-button>
    </div>
    
    <el-card v-if="meeting" style="margin-bottom: 20px;">
      <template #header>
        <div class="card-header">
          <span>{{ meeting.name }}</span>
          <el-tag :type="getStatusType(meeting.status)">
            {{ getStatusText(meeting.status) }}
          </el-tag>
        </div>
      </template>
      
      <el-descriptions :column="2" border>
        <el-descriptions-item label="会议描述">{{ meeting.description || '-' }}</el-descriptions-item>
        <el-descriptions-item label="会议地点">{{ meeting.location }}</el-descriptions-item>
        <el-descriptions-item label="开始时间">{{ formatDate(meeting.start_time) }}</el-descriptions-item>
        <el-descriptions-item label="结束时间">{{ formatDate(meeting.end_time) }}</el-descriptions-item>
        <el-descriptions-item label="打卡时间">
          {{ formatDate(meeting.checkin_start) }} - {{ formatDate(meeting.checkin_end) }}
        </el-descriptions-item>
        <el-descriptions-item label="考勤规则">
          迟到{{ meeting.late_minutes }}分钟 / 缺勤{{ meeting.absence_minutes }}分钟
        </el-descriptions-item>
        <el-descriptions-item label="创建人">{{ meeting.creator_name }}</el-descriptions-item>
        <el-descriptions-item label="创建时间">{{ formatDate(meeting.created_at) }}</el-descriptions-item>
      </el-descriptions>
      
      <div style="margin-top: 20px;">
        <el-button type="primary" @click="showQRCode = true">
          查看打卡二维码
        </el-button>
      </div>
    </el-card>
    
    <el-card>
      <template #header>
        <span>考勤记录</span>
      </template>
      
      <el-table :data="attendanceList" stripe v-loading="loading">
        <el-table-column prop="user_name" label="姓名" width="120" />
        <el-table-column prop="student_id" label="学号" width="150" />
        <el-table-column prop="department" label="科室" width="120" />
        <el-table-column prop="checkin_time" label="打卡时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.checkin_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getAttendanceStatusType(row.status)" size="small">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="checkin_method" label="打卡方式" width="120" />
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[10, 20, 50]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end;"
        @size-change="fetchAttendance"
        @current-change="fetchAttendance"
      />
    </el-card>
    
    <el-dialog v-model="showQRCode" title="打卡二维码" width="400">
      <div class="qr-container">
        <img :src="qrCodeUrl" alt="打卡二维码" style="width: 100%;" />
        <p style="text-align: center; margin-top: 15px; color: #666;">
          使用手机App扫码打卡
        </p>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import api from '@/utils/api'

const route = useRoute()
const router = useRouter()
const meetingId = route.params.id

const meeting = ref(null)
const attendanceList = ref([])
const loading = ref(false)
const showQRCode = ref(false)
const qrCodeUrl = ref('')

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
  const types = { '未开始': 'info', '进行中': 'success', '已结束': 'warning' }
  return types[status] || 'info'
}

const getStatusText = (status) => status || '未知'

const getAttendanceStatusType = (status) => {
  const types = { '正常': 'success', '迟到': 'warning', '缺勤': 'danger', '请假': 'info' }
  return types[status] || 'info'
}

const fetchMeeting = async () => {
  try {
    const res = await api.get(`/meetings/${meetingId}`)
    meeting.value = res.data
    qrCodeUrl.value = `http://localhost:8000/meetings/${meetingId}/qrcode`
  } catch (e) {
    console.error(e)
  }
}

const fetchAttendance = async () => {
  loading.value = true
  try {
    const res = await api.get('/attendance/records', {
      params: {
        meeting_id: meetingId,
        page: pagination.value.page,
        page_size: pagination.value.pageSize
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

const goBack = () => {
  router.back()
}

onMounted(() => {
  fetchMeeting()
  fetchAttendance()
})
</script>
