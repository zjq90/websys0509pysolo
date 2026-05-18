<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">会议打卡</h2>
    </div>
    
    <el-card v-if="meeting" style="max-width: 600px; margin: 0 auto;">
      <template #header>
        <span>{{ meeting.name }}</span>
      </template>
      
      <div class="checkin-info">
        <p><strong>地点：</strong>{{ meeting.location }}</p>
        <p><strong>时间：</strong>{{ formatDate(meeting.start_time) }} - {{ formatDate(meeting.end_time) }}</p>
        <p><strong>打卡时段：</strong>{{ formatDate(meeting.checkin_start) }} - {{ formatDate(meeting.checkin_end) }}</p>
      </div>
      
      <el-divider />
      
      <div class="checkin-actions">
        <div class="checkin-method">
          <el-button type="primary" size="large" @click="locationCheckin" :loading="checkingIn" style="width: 100%;">
            <el-icon style="margin-right: 8px;"><Location /></el-icon>
            定位打卡
          </el-button>
          <p style="text-align: center; margin-top: 10px; color: #666; font-size: 14px;">
            获取当前位置，验证是否在打卡范围内
          </p>
        </div>
        
        <div class="checkin-method" style="margin-top: 30px;">
          <el-button type="success" size="large" @click="manualCheckin" :loading="checkingIn" style="width: 100%;">
            <el-icon style="margin-right: 8px;"><Edit /></el-icon>
            手动打卡
          </el-button>
          <p style="text-align: center; margin-top: 10px; color: #666; font-size: 14px;">
            无需定位，直接完成打卡（仅供测试）
          </p>
        </div>
      </div>
      
      <el-divider />
      
      <div style="text-align: center;">
        <el-button @click="$router.back()">返回</el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { Location, Edit } from '@element-plus/icons-vue'
import api from '@/utils/api'

const route = useRoute()
const router = useRouter()
const meetingId = route.params.meetingId

const meeting = ref(null)
const checkingIn = ref(false)

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString('zh-CN')
}

const fetchMeeting = async () => {
  try {
    const res = await api.get(`/meetings/${meetingId}`)
    meeting.value = res.data
  } catch (e) {
    ElMessage.error('获取会议信息失败')
  }
}

const locationCheckin = async () => {
  if (!navigator.geolocation) {
    ElMessage.error('您的浏览器不支持定位功能')
    return
  }
  
  checkingIn.value = true
  
  navigator.geolocation.getCurrentPosition(
    async (position) => {
      try {
        const latitude = position.coords.latitude
        const longitude = position.coords.longitude
        
        await api.post('/attendance/checkin', {
          meeting_id: meetingId,
          latitude,
          longitude,
          checkin_method: 'location'
        })
        
        ElMessage.success('打卡成功！')
        setTimeout(() => {
          router.push('/attendance')
        }, 1000)
      } catch (error) {
        if (error.response?.data?.detail) {
          ElMessage.error(error.response.data.detail)
        }
      } finally {
        checkingIn.value = false
      }
    },
    (error) => {
      checkingIn.value = false
      ElMessage.error('定位失败：' + error.message)
    }
  )
}

const manualCheckin = async () => {
  checkingIn.value = true
  try {
    await api.post('/attendance/checkin', {
      meeting_id: meetingId,
      latitude: 39.9042,
      longitude: 116.4074,
      checkin_method: 'manual'
    })
    
    ElMessage.success('打卡成功！')
    setTimeout(() => {
      router.push('/attendance')
    }, 1000)
  } catch (error) {
    if (error.response?.data?.detail) {
      ElMessage.error(error.response.data.detail)
    }
  } finally {
    checkingIn.value = false
  }
}

onMounted(() => {
  fetchMeeting()
})
</script>

<style scoped>
.checkin-info p {
  margin: 12px 0;
  line-height: 1.6;
}
</style>
