<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">申请详情</div>
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
    </div>
    
    <div class="card" v-loading="loading">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="申请标题">
          {{ application?.title }}
        </el-descriptions-item>
        <el-descriptions-item label="申请类型">
          {{ application?.workflow_type?.name }}
        </el-descriptions-item>
        <el-descriptions-item label="申请人">
          {{ application?.applicant?.full_name }}
        </el-descriptions-item>
        <el-descriptions-item label="所属科室">
          {{ application?.applicant?.department }}
        </el-descriptions-item>
        <el-descriptions-item label="状态">
          <span :class="['status-tag', `status-${application?.status}`]">
            {{ statusText[application?.status] }}
          </span>
        </el-descriptions-item>
        <el-descriptions-item label="审批进度">
          {{ application?.current_step }} / {{ application?.total_steps }}
        </el-descriptions-item>
        <el-descriptions-item label="申请时间">
          {{ formatDate(application?.application_time) }}
        </el-descriptions-item>
        <el-descriptions-item v-if="application?.completion_time" label="完成时间">
          {{ formatDate(application?.completion_time) }}
        </el-descriptions-item>
      </el-descriptions>
      
      <el-divider />
      
      <h3 class="section-title">申请内容</h3>
      <el-descriptions :column="1" border>
        <el-descriptions-item label="申请内容">
          {{ application?.content?.description || '-' }}
        </el-descriptions-item>
        <el-descriptions-item label="开始日期">
          {{ application?.content?.start_date || '-' }}
        </el-descriptions-item>
        <el-descriptions-item label="结束日期">
          {{ application?.content?.end_date || '-' }}
        </el-descriptions-item>
        <el-descriptions-item label="备注">
          {{ application?.content?.remarks || '-' }}
        </el-descriptions-item>
      </el-descriptions>
      
      <el-divider />
      
      <h3 class="section-title">审批流程</h3>
      <el-steps
        :active="application?.current_step || 0"
        finish-status="success"
        :status="application?.status === 'rejected' ? 'error' : ''"
      >
        <el-step
          v-for="record in application?.approval_records || []"
          :key="record.step_order"
          :title="record.step_name"
          :status="getStepStatus(record)"
        >
          <template #description>
            <div v-if="record.approver">
              {{ record.approver.full_name }}
              <br />
              {{ formatDate(record.approval_time) }}
              <div v-if="record.comment" style="margin-top: 5px; color: #909399;">
                意见：{{ record.comment }}
              </div>
            </div>
            <span v-else style="color: #909399;">待处理</span>
          </template>
        </el-step>
      </el-steps>
      
      <div v-if="isAdmin && application?.status === 'in_progress'" class="action-bar">
        <el-button type="success" @click="showApprovalDialog">
          审批
        </el-button>
      </div>
    </div>
    
    <el-dialog
      v-model="approvalDialogVisible"
      title="申请审批"
      width="500px"
    >
      <el-form :model="approvalForm" label-width="80px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="approvalForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input
            v-model="approvalForm.comment"
            type="textarea"
            :rows="4"
            placeholder="请输入审批意见"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="approvalDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmApproval" :loading="approvalLoading">
          确认
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { workflowApi } from '@/api'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const isAdmin = computed(() => userStore.isAdmin)

const loading = ref(false)
const approvalLoading = ref(false)
const approvalDialogVisible = ref(false)
const application = ref(null)

const approvalForm = reactive({
  status: 'approved',
  comment: ''
})

const statusText = {
  pending: '待提交',
  in_progress: '审批中',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return date ? dayjs(date).format('YYYY-MM-DD HH:mm') : '-'
}

function getStepStatus(record) {
  if (record.status === 'approved') return 'success'
  if (record.status === 'rejected') return 'error'
  if (record.status === 'pending') return 'wait'
  return 'wait'
}

async function loadData() {
  loading.value = true
  try {
    application.value = await workflowApi.getApplicationDetail(route.params.id)
  } catch (error) {
    console.error('Load detail error:', error)
  } finally {
    loading.value = false
  }
}

function showApprovalDialog() {
  approvalForm.status = 'approved'
  approvalForm.comment = ''
  approvalDialogVisible.value = true
}

async function confirmApproval() {
  approvalLoading.value = true
  try {
    await workflowApi.approveApplication(application.value.id, approvalForm)
    ElMessage.success('审批成功')
    approvalDialogVisible.value = false
    loadData()
  } catch (error) {
    console.error('Approval error:', error)
  } finally {
    approvalLoading.value = false
  }
}

function goBack() {
  router.push('/applications')
}

onMounted(() => {
  loadData()
})
</script>

<style scoped lang="scss">
.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin: 20px 0 15px 0;
}

.action-bar {
  margin-top: 30px;
  display: flex;
  justify-content: center;
}
</style>
