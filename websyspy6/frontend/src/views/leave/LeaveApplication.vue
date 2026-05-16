<template>
  <div class="leave-application">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>请假申请</span>
          <el-button type="primary" @click="showAddDialog = true">
            新建申请
          </el-button>
        </div>
      </template>

      <el-table :data="leaveList" style="width: 100%">
        <el-table-column prop="leave_type" label="请假类型" width="120" />
        <el-table-column prop="start_date" label="开始日期" width="120" />
        <el-table-column prop="end_date" label="结束日期" width="120" />
        <el-table-column prop="days" label="天数" width="80" />
        <el-table-column prop="reason" label="请假理由" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="application_date" label="申请时间" width="180">
          <template #default="scope">
            {{ new Date(scope.row.application_date).toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120">
          <template #default="scope">
            <el-button 
              type="warning" 
              link 
              size="small" 
              @click="handleCancel(scope.row)"
              v-if="scope.row.status === '待审核'"
            >
              撤销
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showAddDialog" title="新建请假申请" width="600px">
      <el-form :model="formData" label-width="100px" :rules="rules" ref="formRef">
        <el-form-item label="请假类型" prop="leave_type">
          <el-select v-model="formData.leave_type" style="width: 100%">
            <el-option label="事假" value="事假" />
            <el-option label="病假" value="病假" />
            <el-option label="年假" value="年假" />
            <el-option label="婚假" value="婚假" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
        <el-form-item label="开始日期" prop="start_date">
          <el-date-picker 
            v-model="formData.start_date" 
            type="date" 
            style="width: 100%"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item label="结束日期" prop="end_date">
          <el-date-picker 
            v-model="formData.end_date" 
            type="date" 
            style="width: 100%"
            value-format="YYYY-MM-DD"
          />
        </el-form-item>
        <el-form-item label="天数" prop="days">
          <el-input-number v-model="formData.days" :min="1" style="width: 100%" />
        </el-form-item>
        <el-form-item label="请假理由" prop="reason">
          <el-input v-model="formData.reason" type="textarea" :rows="4" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="submitForm">提交申请</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const leaveList = ref([])
const showAddDialog = ref(false)
const formRef = ref(null)

const formData = ref({
  leave_type: '',
  start_date: '',
  end_date: '',
  days: 1,
  reason: ''
})

const rules = {
  leave_type: [{ required: true, message: '请选择请假类型', trigger: 'change' }],
  start_date: [{ required: true, message: '请选择开始日期', trigger: 'change' }],
  end_date: [{ required: true, message: '请选择结束日期', trigger: 'change' }],
  days: [{ required: true, message: '请填写天数', trigger: 'blur' }],
  reason: [{ required: true, message: '请填写请假理由', trigger: 'blur' }]
}

const getStatusType = (status) => {
  const typeMap = {
    '待审核': 'warning',
    '已通过': 'success',
    '已拒绝': 'danger'
  }
  return typeMap[status] || 'info'
}

const loadLeaveList = async () => {
  try {
    const data = await request.get('/api/leave/applications')
    leaveList.value = data
  } catch (error) {
    console.error('加载请假列表失败:', error)
  }
}

const submitForm = async () => {
  try {
    await formRef.value.validate()
    await request.post('/api/leave/applications', formData.value)
    ElMessage.success('申请提交成功')
    showAddDialog.value = false
    loadLeaveList()
    formData.value = {
      leave_type: '',
      start_date: '',
      end_date: '',
      days: 1,
      reason: ''
    }
  } catch (error) {
    console.error('提交失败:', error)
  }
}

const handleCancel = async (row) => {
  try {
    await request.put(`/api/leave/applications/${row.id}/cancel`)
    ElMessage.success('撤销成功')
    loadLeaveList()
  } catch (error) {
    console.error('撤销失败:', error)
  }
}

onMounted(() => {
  loadLeaveList()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
  font-size: 16px;
}
</style>
