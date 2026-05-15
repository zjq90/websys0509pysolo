<template>
  <div class="status-change-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学籍变更申请</span>
          <el-button type="primary" @click="showApplyDialog = true">
            提交变更申请
          </el-button>
        </div>
      </template>
      
      <el-table :data="changeList" border stripe>
        <el-table-column prop="applyDate" label="申请日期" width="120" />
        <el-table-column prop="changeType" label="变更类型" width="120">
          <template #default="{ row }">
            <el-tag :type="getChangeTypeColor(row.changeType)">
              {{ row.changeType }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="reason" label="变更原因" show-overflow-tooltip />
        <el-table-column prop="status" label="审核状态" width="120">
          <template #default="{ row }">
            <el-tag :type="getStatusColor(row.status)">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="approver" label="审核人" width="100" />
        <el-table-column prop="approveDate" label="审核日期" width="120" />
        <el-table-column prop="remark" label="审核意见" show-overflow-tooltip />
      </el-table>
    </el-card>
    
    <el-dialog v-model="showApplyDialog" title="提交学籍变更申请" width="600px">
      <el-form :model="applyForm" label-width="120px">
        <el-form-item label="变更类型" required>
          <el-select v-model="applyForm.changeType" style="width: 100%">
            <el-option label="休学" value="休学" />
            <el-option label="复学" value="复学" />
            <el-option label="转学" value="转学" />
            <el-option label="退学" value="退学" />
            <el-option label="专业调整" value="专业调整" />
          </el-select>
        </el-form-item>
        <el-form-item label="变更原因" required>
          <el-input
            v-model="applyForm.reason"
            type="textarea"
            :rows="4"
            placeholder="请详细说明变更原因"
          />
        </el-form-item>
        <el-form-item label="预计日期">
          <el-date-picker
            v-model="applyForm.expectedDate"
            type="date"
            placeholder="选择日期"
            style="width: 100%"
          />
        </el-form-item>
        <el-form-item label="附件材料">
          <el-upload
            action="#"
            :auto-upload="false"
            multiple
            :limit="3"
          >
            <el-button type="primary">上传文件</el-button>
            <template #tip>
              <div class="el-upload__tip">
                支持jpg/png/pdf格式，最多上传3个文件
              </div>
            </template>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showApplyDialog = false">取消</el-button>
        <el-button type="primary" @click="handleApply">提交申请</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'

const showApplyDialog = ref(false)

const applyForm = reactive({
  changeType: '',
  reason: '',
  expectedDate: ''
})

const changeList = ref([
  {
    applyDate: '2024-09-15',
    changeType: '专业调整',
    reason: '个人兴趣原因，希望从软件工程转到计算机科学与技术专业',
    status: '审核中',
    approver: '',
    approveDate: '',
    remark: ''
  },
  {
    applyDate: '2024-03-20',
    changeType: '休学',
    reason: '身体原因，需要休养半年',
    status: '已通过',
    approver: '张老师',
    approveDate: '2024-03-25',
    remark: '同意休学，注意身体'
  }
])

const getChangeTypeColor = (type) => {
  const colorMap = {
    '休学': 'warning',
    '复学': 'success',
    '转学': 'info',
    '退学': 'danger',
    '专业调整': 'primary'
  }
  return colorMap[type] || 'info'
}

const getStatusColor = (status) => {
  const colorMap = {
    '审核中': 'warning',
    '已通过': 'success',
    '已拒绝': 'danger'
  }
  return colorMap[status] || 'info'
}

const handleApply = () => {
  if (!applyForm.changeType || !applyForm.reason) {
    ElMessage.warning('请填写必填项')
    return
  }
  changeList.value.unshift({
    applyDate: new Date().toISOString().split('T')[0],
    changeType: applyForm.changeType,
    reason: applyForm.reason,
    status: '审核中',
    approver: '',
    approveDate: '',
    remark: ''
  })
  showApplyDialog.value = false
  ElMessage.success('变更申请已提交，请等待审核')
  applyForm.changeType = ''
  applyForm.reason = ''
  applyForm.expectedDate = ''
}
</script>

<style scoped>
.status-change-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 18px;
  font-weight: bold;
}
</style>
