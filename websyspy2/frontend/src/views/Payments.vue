<template>
  <div class="payments">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>缴费管理</span>
          <div>
            <el-button type="primary" @click="handleAdd">手动缴费</el-button>
            <el-upload
              :show-file-list="false"
              :before-upload="handleImport"
              accept=".xlsx,.xls,.csv"
            >
              <el-button type="success">批量导入</el-button>
            </el-upload>
          </div>
        </div>
      </template>

      <el-alert
        title="欠费统计"
        type="warning"
        :closable="false"
        style="margin-bottom: 20px;"
      >
        <span>欠费人数：{{ arrearsInfo.total || 0 }} 人，欠费总金额：{{ arrearsInfo.total_arrears || 0 }} 元</span>
      </el-alert>

      <el-table :data="payments" border stripe>
        <el-table-column prop="student_id" label="学号" width="120">
          <template #default="{ row }">
            {{ studentsMap[row.student_id]?.student_id }}
          </template>
        </el-table-column>
        <el-table-column prop="student_name" label="姓名" width="100">
          <template #default="{ row }">
            {{ studentsMap[row.student_id]?.name }}
          </template>
        </el-table-column>
        <el-table-column prop="payment_no" label="缴费单号" width="150" />
        <el-table-column prop="amount" label="金额" width="100">
          <template #default="{ row }">
            ¥{{ row.amount }}
          </template>
        </el-table-column>
        <el-table-column prop="payment_type" label="类型" width="100" />
        <el-table-column prop="academic_year" label="学年" width="100" />
        <el-table-column prop="payment_date" label="缴费日期" width="120" />
        <el-table-column prop="source" label="来源" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag type="success">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" title="添加缴费" width="500px">
      <el-form :model="paymentForm" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="学生" prop="student_id">
          <el-select v-model="paymentForm.student_id" filterable placeholder="请选择学生">
            <el-option
              v-for="student in studentList"
              :key="student.id"
              :label="`${student.student_id} - ${student.name}`"
              :value="student.id"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="金额" prop="amount">
          <el-input-number v-model="paymentForm.amount" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="缴费类型" prop="payment_type">
          <el-select v-model="paymentForm.payment_type">
            <el-option label="学费" value="学费" />
            <el-option label="住宿费" value="住宿费" />
            <el-option label="其他" value="其他" />
          </el-select>
        </el-form-item>
        <el-form-item label="学年" prop="academic_year">
          <el-input v-model="paymentForm.academic_year" placeholder="如：2024-2025" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

const payments = ref([])
const studentList = ref([])
const arrearsInfo = ref({})
const dialogVisible = ref(false)
const saving = ref(false)
const formRef = ref()

const paymentForm = reactive({
  student_id: null,
  amount: 0,
  payment_type: '学费',
  academic_year: ''
})

const rules = {
  student_id: [{ required: true, message: '请选择学生', trigger: 'change' }],
  amount: [{ required: true, message: '请输入金额', trigger: 'blur' }]
}

const studentsMap = computed(() => {
  const map = {}
  studentList.value.forEach(s => {
    map[s.id] = s
  })
  return map
})

const loadPayments = async () => {
  try {
    const response = await api.get('/payments')
    payments.value = response.data
  } catch (error) {
    ElMessage.error('加载缴费记录失败')
  }
}

const loadStudents = async () => {
  try {
    const response = await api.get('/students', { params: { page_size: 1000 } })
    studentList.value = response.data.data
  } catch (error) {
    ElMessage.error('加载学生列表失败')
  }
}

const loadArrearsInfo = async () => {
  try {
    const response = await api.get('/payments/arrears')
    arrearsInfo.value = response.data
  } catch (error) {
    ElMessage.error('加载欠费信息失败')
  }
}

const handleAdd = () => {
  Object.assign(paymentForm, {
    student_id: null,
    amount: 0,
    payment_type: '学费',
    academic_year: ''
  })
  dialogVisible.value = true
}

const handleSave = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      saving.value = true
      try {
        await api.post('/payments', paymentForm)
        ElMessage.success('缴费成功')
        dialogVisible.value = false
        loadPayments()
        loadArrearsInfo()
      } catch (error) {
        ElMessage.error('保存失败')
      } finally {
        saving.value = false
      }
    }
  })
}

const handleImport = async (file) => {
  const formData = new FormData()
  formData.append('file', file)
  
  try {
    const response = await api.post('/payments/import', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    ElMessage.success(`导入成功：${response.data.success} 条，失败：${response.data.failed} 条`)
    loadPayments()
    loadArrearsInfo()
  } catch (error) {
    ElMessage.error('导入失败')
  }
  return false
}

onMounted(() => {
  loadPayments()
  loadStudents()
  loadArrearsInfo()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
