<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">审批管理</div>
    </div>
    
    <el-tabs v-model="activeTab">
      <el-tab-pane label="成果审批" name="achievement">
        <div class="card">
          <div class="search-bar">
            <el-select
              v-model="achievementSearch.achievement_type_id"
              placeholder="成果类型"
              clearable
              style="width: 180px"
            >
              <el-option
                v-for="type in achievementTypes"
                :key="type.id"
                :label="type.name"
                :value="type.id"
              />
            </el-select>
            
            <el-button type="primary" @click="loadAchievements">
              <el-icon><Search /></el-icon>
              搜索
            </el-button>
          </div>
          
          <el-table :data="achievementList" v-loading="achievementLoading" stripe>
            <el-table-column prop="title" label="成果名称" min-width="200" />
            <el-table-column prop="achievement_type.name" label="类型" width="140" />
            <el-table-column prop="owner.full_name" label="申请人" width="120" />
            <el-table-column prop="owner.department" label="科室" width="160" />
            <el-table-column label="状态" width="100">
              <template #default="{ row }">
                <span :class="['status-tag', `status-${row.status}`]">
                  {{ statusText[row.status] }}
                </span>
              </template>
            </el-table-column>
            <el-table-column prop="application_time" label="申请时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.application_time) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="180" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" link @click="viewAchievementDetail(row)">查看</el-button>
                <el-button
                  v-if="row.status === 'pending'"
                  type="success"
                  link
                  @click="approveAchievement(row)"
                >
                  审批
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-tab-pane>
      
      <el-tab-pane label="申请审批" name="application">
        <div class="card">
          <div class="search-bar">
            <el-select
              v-model="applicationSearch.workflow_type_id"
              placeholder="申请类型"
              clearable
              style="width: 180px"
            >
              <el-option
                v-for="type in workflowTypes"
                :key="type.id"
                :label="type.name"
                :value="type.id"
              />
            </el-select>
            
            <el-button type="primary" @click="loadApplications">
              <el-icon><Search /></el-icon>
              搜索
            </el-button>
          </div>
          
          <el-table :data="applicationList" v-loading="applicationLoading" stripe>
            <el-table-column prop="title" label="申请名称" min-width="200" />
            <el-table-column prop="workflow_type.name" label="类型" width="140" />
            <el-table-column prop="applicant.full_name" label="申请人" width="120" />
            <el-table-column prop="applicant.department" label="科室" width="160" />
            <el-table-column label="审批进度" width="120">
              <template #default="{ row }">
                {{ row.current_step }} / {{ row.total_steps }}
              </template>
            </el-table-column>
            <el-table-column label="状态" width="100">
              <template #default="{ row }">
                <span :class="['status-tag', `status-${row.status}`]">
                  {{ appStatusText[row.status] }}
                </span>
              </template>
            </el-table-column>
            <el-table-column prop="application_time" label="申请时间" width="160">
              <template #default="{ row }">
                {{ formatDate(row.application_time) }}
              </template>
            </el-table-column>
            <el-table-column label="操作" width="180" fixed="right">
              <template #default="{ row }">
                <el-button type="primary" link @click="viewApplicationDetail(row)">查看</el-button>
                <el-button
                  v-if="row.status === 'in_progress'"
                  type="success"
                  link
                  @click="approveApplication(row)"
                >
                  审批
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-tab-pane>
    </el-tabs>
    
    <el-dialog
      v-model="achievementApprovalVisible"
      title="成果审批"
      width="500px"
    >
      <el-form :model="achievementApprovalForm" label-width="80px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="achievementApprovalForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input
            v-model="achievementApprovalForm.comment"
            type="textarea"
            :rows="4"
            placeholder="请输入审批意见"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="achievementApprovalVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmAchievementApproval" :loading="approvalLoading">
          确认
        </el-button>
      </template>
    </el-dialog>
    
    <el-dialog
      v-model="applicationApprovalVisible"
      title="申请审批"
      width="500px"
    >
      <el-form :model="applicationApprovalForm" label-width="80px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="applicationApprovalForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input
            v-model="applicationApprovalForm.comment"
            type="textarea"
            :rows="4"
            placeholder="请输入审批意见"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="applicationApprovalVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmApplicationApproval" :loading="approvalLoading">
          确认
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import dayjs from 'dayjs'
import { achievementApi, workflowApi } from '@/api'

const router = useRouter()

const activeTab = ref('achievement')
const approvalLoading = ref(false)
const achievementLoading = ref(false)
const applicationLoading = ref(false)

const achievementList = ref([])
const achievementTypes = ref([])
const achievementSearch = reactive({
  achievement_type_id: null
})

const applicationList = ref([])
const workflowTypes = ref([])
const applicationSearch = reactive({
  workflow_type_id: null
})

const achievementApprovalVisible = ref(false)
const applicationApprovalVisible = ref(false)
const currentAchievement = ref(null)
const currentApplication = ref(null)

const achievementApprovalForm = reactive({
  status: 'approved',
  comment: ''
})

const applicationApprovalForm = reactive({
  status: 'approved',
  comment: ''
})

const statusText = {
  pending: '待审批',
  approved: '已通过',
  rejected: '已拒绝'
}

const appStatusText = {
  pending: '待提交',
  in_progress: '审批中',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

async function loadAchievementTypes() {
  try {
    achievementTypes.value = await achievementApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadWorkflowTypes() {
  try {
    workflowTypes.value = await workflowApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadAchievements() {
  achievementLoading.value = true
  try {
    const params = {
      ...achievementSearch,
      status: 'pending'
    }
    achievementList.value = await achievementApi.getList(params)
  } catch (error) {
    console.error('Load achievements error:', error)
  } finally {
    achievementLoading.value = false
  }
}

async function loadApplications() {
  applicationLoading.value = true
  try {
    applicationList.value = await workflowApi.getPendingApprovals()
  } catch (error) {
    console.error('Load applications error:', error)
  } finally {
    applicationLoading.value = false
  }
}

function viewAchievementDetail(row) {
  router.push(`/achievements/detail/${row.id}`)
}

function viewApplicationDetail(row) {
  router.push(`/applications/detail/${row.id}`)
}

function approveAchievement(row) {
  currentAchievement.value = row
  achievementApprovalForm.status = 'approved'
  achievementApprovalForm.comment = ''
  achievementApprovalVisible.value = true
}

function approveApplication(row) {
  currentApplication.value = row
  applicationApprovalForm.status = 'approved'
  applicationApprovalForm.comment = ''
  applicationApprovalVisible.value = true
}

async function confirmAchievementApproval() {
  if (!currentAchievement.value) return
  
  approvalLoading.value = true
  try {
    await achievementApi.approve(currentAchievement.value.id, achievementApprovalForm)
    ElMessage.success('审批成功')
    achievementApprovalVisible.value = false
    loadAchievements()
  } catch (error) {
    console.error('Approval error:', error)
  } finally {
    approvalLoading.value = false
  }
}

async function confirmApplicationApproval() {
  if (!currentApplication.value) return
  
  approvalLoading.value = true
  try {
    await workflowApi.approveApplication(currentApplication.value.id, applicationApprovalForm)
    ElMessage.success('审批成功')
    applicationApprovalVisible.value = false
    loadApplications()
  } catch (error) {
    console.error('Approval error:', error)
  } finally {
    approvalLoading.value = false
  }
}

onMounted(() => {
  loadAchievementTypes()
  loadWorkflowTypes()
  loadAchievements()
  loadApplications()
})
</script>
