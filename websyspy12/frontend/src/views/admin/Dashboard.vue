<template>
  <div class="container">
    <div class="page-header">
      <h2>控制台</h2>
    </div>
    
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-value">{{ stats.totalUsers }}</div>
        <div class="stat-label">用户总数</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.pendingQualifications }}</div>
        <div class="stat-label">待审批资格申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.pendingRecruitments }}</div>
        <div class="stat-label">待审批招录申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.pendingApplications }}</div>
        <div class="stat-label">待处理报名申请</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.totalPlans }}</div>
        <div class="stat-label">招录计划数</div>
      </div>
      <div class="stat-card">
        <div class="stat-value">{{ stats.totalAdvisors }}</div>
        <div class="stat-label">导师库人数</div>
      </div>
    </div>

    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
      <div class="page-content">
        <h3 style="margin-bottom: 16px;">最近申请</h3>
        <el-table :data="recentQualifications" size="small">
          <el-table-column prop="applicant_name" label="申请人" width="100" />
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
        <h3 style="margin-bottom: 16px;">最新报名申请</h3>
        <el-table :data="recentApplications" size="small">
          <el-table-column prop="student_name" label="申请人" width="100" />
          <el-table-column prop="advisor_name" label="申请导师" width="100" />
          <el-table-column prop="current_stage" label="当前阶段" width="120" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :class="'status-tag status-' + row.status" effect="plain">
                {{ getApplicationStatusText(row.status) }}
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
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { adminAPI } from '@/api'
import dayjs from 'dayjs'

const stats = reactive({
  totalUsers: 0,
  pendingQualifications: 0,
  pendingRecruitments: 0,
  pendingApplications: 0,
  totalPlans: 0,
  totalAdvisors: 0
})

const recentQualifications = ref([])
const recentApplications = ref([])

onMounted(() => {
  loadStats()
  loadRecentData()
})

async function loadStats() {
  try {
    const [users, quals, recs, apps, plans, advisors] = await Promise.all([
      adminAPI.getUsers(),
      adminAPI.getAdvisorQualifications({ status: 'pending' }),
      adminAPI.getRecruitmentApplications({ status: 'pending' }),
      adminAPI.getApplications({ status: 'pending' }),
      adminAPI.getRecruitmentPlans(),
      adminAPI.getAdvisorLibrary()
    ])
    stats.totalUsers = users.length
    stats.pendingQualifications = quals.length
    stats.pendingRecruitments = recs.length
    stats.pendingApplications = apps.length
    stats.totalPlans = plans.length
    stats.totalAdvisors = advisors.length
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

async function loadRecentData() {
  try {
    const [quals, apps] = await Promise.all([
      adminAPI.getAdvisorQualifications({ limit: 5 }),
      adminAPI.getApplications({ limit: 5 })
    ])
    recentQualifications.value = quals
    recentApplications.value = apps
  } catch (error) {
    console.error('加载最近数据失败:', error)
  }
}

function formatTime(time) {
  return dayjs(time).format('YYYY-MM-DD HH:mm')
}

function getStatusText(status) {
  const map = { pending: '待审批', approved: '已通过', rejected: '未通过', returned: '已退回' }
  return map[status] || status
}

function getApplicationStatusText(status) {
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
