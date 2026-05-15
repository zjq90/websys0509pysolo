<template>
  <div class="thesis-page">
    <el-card>
      <template #header>
        <span>论文管理</span>
      </template>
      
      <el-table :data="theses" style="width: 100%" v-loading="loading">
        <el-table-column prop="student.user.real_name" label="学生姓名" width="120">
          <template #default="{ row }">
            {{ row.student?.user?.real_name }}
          </template>
        </el-table-column>
        <el-table-column prop="student.student_no" label="学号" width="120">
          <template #default="{ row }">
            {{ row.student?.student_no }}
          </template>
        </el-table-column>
        <el-table-column prop="title" label="论文题目" width="200" />
        <el-table-column prop="status" label="状态" width="150">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="proposal_submitted_at" label="开题提交时间" width="180">
          <template #default="{ row }">
            {{ row.proposal_submitted_at ? new Date(row.proposal_submitted_at).toLocaleString() : '-' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-dropdown @command="(cmd) => handleAction(cmd, row)">
              <el-button type="primary" size="small">
                操作 <el-icon class="el-icon--right"><ArrowDown /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="proposal">开题报告</el-dropdown-item>
                  <el-dropdown-item command="midterm" v-if="row.status === 'proposal_approved'">中期检查</el-dropdown-item>
                  <el-dropdown-item command="approve" v-if="row.status === 'proposal_submitted'">通过开题</el-dropdown-item>
                  <el-dropdown-item command="reject" v-if="row.status === 'proposal_submitted'">驳回开题</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showProposalDialog" title="开题报告" width="700px">
      <el-form :model="proposalForm" label-width="100px">
        <el-form-item label="论文题目" prop="title">
          <el-input v-model="proposalForm.title" />
        </el-form-item>
        <el-form-item label="开题内容" prop="content">
          <el-input v-model="proposalForm.content" type="textarea" :rows="10" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showProposalDialog = false">取消</el-button>
        <el-button type="primary" @click="submitProposal">提交开题</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const loading = ref(false)
const theses = ref([])
const showProposalDialog = ref(false)
const currentThesisId = ref(null)

const proposalForm = reactive({
  title: '',
  content: ''
})

const getStatusType = (status) => {
  const typeMap = {
    draft: 'info',
    proposal_submitted: 'warning',
    proposal_approved: 'success',
    proposal_rejected: 'danger',
    midterm_submitted: 'warning',
    midterm_passed: 'success',
    midterm_failed: 'danger',
    completed: 'success'
  }
  return typeMap[status] || 'info'
}

const getStatusText = (status) => {
  const textMap = {
    draft: '草稿',
    proposal_submitted: '开题已提交',
    proposal_approved: '开题已通过',
    proposal_rejected: '开题已驳回',
    midterm_submitted: '中期已提交',
    midterm_passed: '中期已通过',
    midterm_failed: '中期未通过',
    completed: '已完成'
  }
  return textMap[status] || status
}

const loadTheses = async () => {
  loading.value = true
  try {
    theses.value = await request.get('/theses')
  } catch (error) {
    ElMessage.error('加载论文列表失败')
  } finally {
    loading.value = false
  }
}

const handleAction = (command, row) => {
  currentThesisId.value = row.id
  if (command === 'proposal') {
    proposalForm.title = row.title || ''
    showProposalDialog.value = true
  } else if (command === 'midterm') {
    ElMessage.info('中期检查功能开发中...')
  } else if (command === 'approve') {
    approveProposal(row)
  } else if (command === 'reject') {
    rejectProposal(row)
  }
}

const submitProposal = async () => {
  try {
    await request.put(`/theses/${currentThesisId.value}/proposal`, proposalForm)
    ElMessage.success('开题报告已提交')
    showProposalDialog.value = false
    loadTheses()
  } catch (error) {
    ElMessage.error('提交失败')
  }
}

const approveProposal = async (row) => {
  try {
    await ElMessageBox.confirm('确定通过该学生的开题报告吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request.post(`/theses/${row.id}/proposal/approve`, {
      comment: '同意开题',
      approved: true
    })
    ElMessage.success('已通过开题')
    loadTheses()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const rejectProposal = async (row) => {
  try {
    const { value: comment } = await ElMessageBox.prompt('请输入驳回原因', '驳回开题', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      inputType: 'textarea'
    })
    await request.post(`/theses/${row.id}/proposal/approve`, {
      comment: comment || '开题未通过',
      approved: false
    })
    ElMessage.success('已驳回开题')
    loadTheses()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

onMounted(() => {
  loadTheses()
})
</script>
