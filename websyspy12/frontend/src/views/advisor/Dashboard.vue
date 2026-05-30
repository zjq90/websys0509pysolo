<template>
  <div class="container">
    <div class="page-header">
      <h2>控制台</h2>
    </div>
    
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-value">{{ stats.qualificationCount }}</div>
        <div class="stat-label">资格申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.recruitmentCount }}</div>
        <div class="stat-label">招录申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.pendingApplicants }}</div>
        <div class="stat-label">待处理报名</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.totalApplicants }}</div>
        <div class="stat-label">报名总数</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.quota }}</div>
        <div class="stat-label">招录名额</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.notifications }}</div>
        <div class="stat-label">未读通知</div>
      </div>
    </div>

    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
      <div class="page-content">
        <h3 style="margin-bottom: 16px;">我的资格申请</h3>
        <el-table :data="qualifications" size="small">
          <el-table-column prop="type" label="类型" width="100">
            <template #default="{ row }">
              <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
                {{ row.type === 'mobile' ? '流动站' : '工作站' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="department" label="科室" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :class="'status-tag status-' + row.status" effect="plain">
                {{ getStatusText(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="申请时间" width="160">
            <template #default="{ row }">
              {{ formatTime(row.created_at) }}
            </template>
          </el-table-column>
        </el-table>
      </div>

      <div class="page-content">
        <h3 style="margin-bottom: 16px;">我的招录申请</h3>
        <el-table :data="recruitments" size="small">
          <el-table-column prop="type" label="类型" width="100">
            <template #default="{ row }">
              <el-tag :type="row.type === 'mobile' ? 'primary' : 'success'">
                {{ row.type === 'mobile' ? '流动站' : '工作站' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="quota" label="名额" width="80" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :class="'status-tag status-' + row.status" effect="plain">
                {{ getStatusText(row.status) }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="created_at" label="申请时间" width="160">
            <template #default="{ row }">
              {{ formatTime(row.created_at) }}
            </template>
          </el-table-column>
        </el-table>
      </div>
    </div>

    <div class="page-content" style="margin-top: 20px;">
      <h3 style="margin-bottom: 16px;">最新报名申请</h3>
      <el-table :data="applicants" size="small">
        <el-table-column prop="student_name" label="申请人" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="education" label="学历" width="100" />
        <el-table-column prop="graduation_school" label="毕业院校" />
        <el-table-column prop="major" label="专业" />
        <el-table-column prop="current_stage" label="当前阶段" width="120">
          <template #default="{ row }">
            <el-tag type="info">{{ getStageText(row.current_stage) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :class="'status-tag status-' + row.status" effect="plain">
              {{ getApplicantStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="160">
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
import { advisorAPI } from '@/api'
import { useUserStore } from '@/store'
import dayjs from 'dayjs'

const userStore = useUserStore()

const stats = reactive({
  qualificationCount: 0,
  recruitmentCount: 0,
  pendingApplicants: 0,
  totalApplicants: 0,
  quota: 0,
  notifications: 0
})

const qualifications = ref([])
const recruitments = ref([])
const applicants = ref([])

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const [quals, recs, apps, unread] = await Promise.all([
      advisorAPI.getAdvisorQualifications(),
      advisorAPI.getRecruitmentApplications(),
      advisorAPI.getMyApplicants(),
      userStore.fetchUnreadCount()
    ])
    qualifications.value = quals.slice(0, 5)
    recruitments.value = recs.slice(0, 5)
    applicants.value = apps.slice(0, 5)
    
    stats.qualificationCount = quals.length
    stats.recruitmentCount = recs.length
    stats.totalApplicants = apps.length
    stats.pendingApplicants = apps.filter(a => a.current_stage === 'advisor_interview').length
    stats.quota = recs.reduce((sum, r) => sum + (r.quota || 0), 0)
    stats.notifications = unread
  } catch (error) {
    console.error('加载数据失败:', error)
  }
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}

function getStatusText(status) {
  const map = { pending: '待审批', approved: '已通过', rejected: '未通过', returned: '已退回' }
  return map[status] || status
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

function getApplicantStatusText(status) {
  const map = {
    pending: '待处理',
    reviewing: '审核中',
    interview: '面试中',
    final_review: '最终审核',
    pre_admitted: '预录用',
    admitted: '已录取',
    rejected: '已拒绝'
  }
  return map[status] || status
}
</script>
