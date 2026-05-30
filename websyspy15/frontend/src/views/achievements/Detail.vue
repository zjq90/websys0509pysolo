<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">成果详情</div>
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
    </div>
    
    <div class="card" v-loading="loading">
      <el-descriptions :column="2" border>
        <el-descriptions-item label="成果标题">
          {{ achievement?.title }}
        </el-descriptions-item>
        <el-descriptions-item label="成果类型">
          {{ achievement?.achievement_type?.name }}
        </el-descriptions-item>
        <el-descriptions-item label="申请人">
          {{ achievement?.owner?.full_name }}
        </el-descriptions-item>
        <el-descriptions-item label="所属科室">
          {{ achievement?.owner?.department }}
        </el-descriptions-item>
        <el-descriptions-item label="状态">
          <span :class="['status-tag', `status-${achievement?.status}`]">
            {{ statusText[achievement?.status] }}
          </span>
        </el-descriptions-item>
        <el-descriptions-item label="申请时间">
          {{ formatDate(achievement?.application_time) }}
        </el-descriptions-item>
        <el-descriptions-item v-if="achievement?.approval_time" label="审批时间">
          {{ formatDate(achievement?.approval_time) }}
        </el-descriptions-item>
        <el-descriptions-item v-if="achievement?.approver" label="审批人">
          {{ achievement?.approver?.full_name }}
        </el-descriptions-item>
      </el-descriptions>
      
      <el-divider />
      
      <h3 class="section-title">详细信息</h3>
      <el-descriptions :column="1" border v-if="achievement?.achievement_type">
        <template v-for="(field, key) in achievement.achievement_type.fields" :key="key">
          <el-descriptions-item :label="field.label">
            {{ achievement.content?.[key] || '-' }}
          </el-descriptions-item>
        </template>
      </el-descriptions>
      
      <el-divider v-if="achievement?.approval_comment" />
      
      <div v-if="achievement?.approval_comment" class="approval-comment">
        <h4>审批意见：</h4>
        <p>{{ achievement.approval_comment }}</p>
      </div>
      
      <div class="action-bar">
        <el-button
          v-if="isPostdoc && achievement?.is_editable"
          type="primary"
          @click="editAchievement"
        >
          编辑
        </el-button>
        <el-button
          v-if="isPostdoc && achievement?.status === 'pending'"
          type="success"
          @click="submitApproval"
        >
          提交审批
        </el-button>
        <el-button
          v-if="isAdmin && achievement?.status === 'pending'"
          type="success"
          @click="showApprovalDialog"
        >
          审批
        </el-button>
      </div>
    </div>
    
    <el-dialog
      v-model="approvalDialogVisible"
      title="成果审批"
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
import { ElMessage, ElMessageBox } from 'element-plus'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { achievementApi } from '@/api'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const isAdmin = computed(() => userStore.isAdmin)
const isPostdoc = computed(() => userStore.isPostdoc)

const loading = ref(false)
const approvalLoading = ref(false)
const approvalDialogVisible = ref(false)
const achievement = ref(null)

const approvalForm = reactive({
  status: 'approved',
  comment: ''
})

const statusText = {
  pending: '待审批',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return date ? dayjs(date).format('YYYY-MM-DD HH:mm') : '-'
}

async function loadData() {
  loading.value = true
  try {
    achievement.value = await achievementApi.getDetail(route.params.id)
  } catch (error) {
    console.error('Load detail error:', error)
  } finally {
    loading.value = false
  }
}

function editAchievement() {
  router.push(`/achievements/edit/${achievement.value.id}`)
}

async function submitApproval() {
  try {
    await ElMessageBox.confirm(
      '确定要提交该成果进行审批吗？提交后将无法修改。',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await achievementApi.submit(achievement.value.id)
    ElMessage.success('提交成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('Submit error:', error)
    }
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
    await achievementApi.approve(achievement.value.id, approvalForm)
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
  router.push('/achievements')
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

.approval-comment {
  padding: 15px;
  background-color: #f5f7fa;
  border-radius: 6px;
  
  h4 {
    margin: 0 0 10px 0;
    color: #606266;
  }
  
  p {
    margin: 0;
    color: #303133;
  }
}

.action-bar {
  margin-top: 30px;
  display: flex;
  gap: 10px;
  justify-content: center;
}
</style>
