<template>
  <div class="container">
    <div class="page-header">
      <h2>控制台</h2>
    </div>
    
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-value">{{ stats.applicationCount }}</div>
        <div class="stat-label">我的申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.pendingCount }}</div>
        <div class="stat-label">待审核</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.approvedCount }}</div>
        <div class="stat-label">已通过</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.notifications }}</div>
        <div class="stat-label">未读通知</div>
      </div>
    </div>

    <div class="page-content">
      <h3 style="margin-bottom: 16px;">我的申请记录</h3>
      <el-table :data="applications" size="default" border>
        <el-table-column prop="plan_name" label="招录计划" />
        <el-table-column prop="advisor_name" label="申请导师" width="100" />
        <el-table-column prop="research_direction" label="研究方向" show-overflow-tooltip />
        <el-table-column prop="current_stage" label="当前阶段" width="120">
          <template #default="{ row }">
            <el-tag type="info">{{ getStageText(row.current_stage) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :class="'status-tag status-' + row.status" effect="plain">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="附件" width="80">
          <template #default="{ row }">
            <el-tag v-if="row.attachments && row.attachments.length > 0" type="success">有</el-tag>
            <el-tag v-else type="info">无</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" type="primary" link @click="viewDetail(row)">查看</el-button>
            <el-button v-if="row.status === 'returned'" size="small" type="warning" link @click="editApplication(row)">
              修改
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </div>

    <div class="page-content" style="margin-top: 20px;">
      <h3 style="margin-bottom: 16px;">最新通知</h3>
      <el-table :data="notifications" size="small">
        <el-table-column prop="title" label="标题" />
        <el-table-column prop="content" label="内容" show-overflow-tooltip />
        <el-table-column prop="type" label="类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.type === 'approval' ? 'success' : row.type === 'rejection' ? 'danger' : 'info'">
              {{ getNoticeType(row.type) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="时间" width="160">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>
      </el-table>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { studentAPI, commonAPI } from '@/api'
import { useUserStore } from '@/store'
import dayjs from 'dayjs'

const router = useRouter()
const userStore = useUserStore()

const stats = reactive({
  applicationCount: 0,
  pendingCount: 0,
  approvedCount: 0,
  notifications: 0
})

const applications = ref([])
const notifications = ref([])

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const [apps, notices, unread] = await Promise.all([
      studentAPI.getMyApplications(),
      commonAPI.getNotifications({ limit: 5 }),
      userStore.fetchUnreadCount()
    ])
    applications.value = apps
    notifications.value = notices
    stats.applicationCount = apps.length
    stats.pendingCount = apps.filter(a => ['pending', 'reviewing', 'interview', 'final_review'].includes(a.status)).length
    stats.approvedCount = apps.filter(a => ['pre_admitted', 'admitted'].includes(a.status)).length
    stats.notifications = unread
  } catch (error) {
    console.error('加载数据失败:', error)
  }
}

function viewDetail(row) {
  router.push({ path: '/student/applications', query: { id: row.id } })
}

function editApplication(row) {
  router.push({ path: '/student/applications/edit', query: { id: row.id } })
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}

function getStageText(stage) {
  const map = {
    document_review: '资料初审',
    advisor_interview: '导师面试',
    admin_review: '学院审核',
    pre_admission: '预录用',
    admission: '正式录取'
  }
  return map[stage] || stage
}

function getStatusText(status) {
  const map = {
    pending: '待处理',
    reviewing: '审核中',
    interview: '面试中',
    final_review: '最终审核',
    pre_admitted: '预录用',
    admitted: '已录取',
    rejected: '已拒绝',
    returned: '已退回'
  }
  return map[status] || status
}

function getNoticeType(type) {
  const map = {
    approval: '审批通知',
    rejection: '拒绝通知',
    info: '系统通知'
  }
  return map[type] || type
}
</script>
