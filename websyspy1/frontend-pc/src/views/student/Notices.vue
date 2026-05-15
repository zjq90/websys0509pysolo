<template>
  <div class="notices">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>通知公告</span>
        </div>
      </template>
      <el-timeline>
        <el-timeline-item
          v-for="notice in notices"
          :key="notice.id"
          :timestamp="notice.create_time"
          placement="top"
        >
          <el-card class="notice-item" shadow="hover" @click="viewNotice(notice)">
            <h4>{{ notice.title }}</h4>
            <p class="notice-content">{{ notice.content.substring(0, 100) }}...</p>
            <div class="notice-meta">
              <el-tag size="small" :type="getNoticeType(notice.notice_type)">
                {{ getNoticeTypeName(notice.notice_type) }}
              </el-tag>
              <span class="views">浏览 {{ notice.view_count }} 次</span>
            </div>
          </el-card>
        </el-timeline-item>
      </el-timeline>
    </el-card>

    <el-dialog v-model="dialogVisible" title="通知详情" width="600px">
      <div v-if="currentNotice">
        <h3>{{ currentNotice.title }}</h3>
        <p style="color: #999; margin: 10px 0;">
          发布时间：{{ currentNotice.create_time }}
        </p>
        <div style="line-height: 1.8;">
          {{ currentNotice.content }}
        </div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '@/utils/request'

const notices = ref([])
const dialogVisible = ref(false)
const currentNotice = ref(null)

const getNoticeType = (type) => {
  const types = { admission: 'success', exam: 'warning', other: 'info' }
  return types[type] || 'info'
}

const getNoticeTypeName = (type) => {
  const types = { admission: '招生通知', exam: '考试通知', other: '其他通知' }
  return types[type] || '其他通知'
}

const viewNotice = (notice) => {
  currentNotice.value = notice
  dialogVisible.value = true
}

const fetchNotices = async () => {
  try {
    const data = await request({ url: '/student/notices', method: 'get' })
    notices.value = data
  } catch (error) {
    notices.value = [
      { id: 1, title: '2024年硕士研究生招生简章', content: '欢迎报考我校2024年硕士研究生。报名时间：2023年10月5日至10月25日。考试时间：2023年12月23日至24日。', notice_type: 'admission', view_count: 256, create_time: '2024-01-10 10:00:00' },
      { id: 2, title: '初试成绩查询通知', content: '2024年硕士研究生招生考试初试成绩将于2月26日公布，考生可登录系统查询。', notice_type: 'exam', view_count: 420, create_time: '2024-02-20 09:30:00' },
      { id: 3, title: '复试安排通知', content: '复试时间定于3月20日-3月25日，具体安排请关注各学院通知。', notice_type: 'exam', view_count: 189, create_time: '2024-03-15 14:00:00' }
    ]
  }
}

onMounted(() => {
  fetchNotices()
})
</script>

<style scoped>
.notices {
  padding: 10px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.notice-item {
  cursor: pointer;
  margin-bottom: 10px;
}

.notice-item h4 {
  margin: 0 0 10px 0;
  color: #333;
}

.notice-content {
  color: #666;
  margin-bottom: 10px;
  line-height: 1.6;
}

.notice-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.views {
  color: #999;
  font-size: 12px;
}
</style>
