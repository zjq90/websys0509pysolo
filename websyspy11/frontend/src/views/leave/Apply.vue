<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">申请请假</h2>
    </div>
    
    <el-card>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px" style="max-width: 600px;">
        <el-form-item label="请假类型" prop="leave_type_id">
          <el-select v-model="form.leave_type_id" placeholder="请选择请假类型" style="width: 100%;">
            <el-option
              v-for="type in leaveTypes"
              :key="type.id"
              :label="type.name"
              :value="type.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="开始日期" prop="start_date">
          <el-date-picker
            v-model="form.start_date"
            type="date"
            placeholder="选择开始日期"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="结束日期" prop="end_date">
          <el-date-picker
            v-model="form.end_date"
            type="date"
            placeholder="选择结束日期"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="请假天数">
          <span v-if="form.start_date && form.end_date">
            {{ calculateDays }}天
          </span>
          <span v-else>请选择开始和结束日期</span>
        </el-form-item>
        
        <el-form-item label="请假原因" prop="reason">
          <el-input
            v-model="form.reason"
            type="textarea"
            :rows="4"
            placeholder="请输入请假原因"
          />
        </el-form-item>
        
        <el-form-item label="上传附件">
          <el-upload
            ref="uploadRef"
            :action="uploadUrl"
            :headers="uploadHeaders"
            :on-success="handleUploadSuccess"
            :on-error="handleUploadError"
            :before-upload="beforeUpload"
            :limit="1"
            accept=".jpg,.jpeg,.png,.pdf"
          >
            <el-button type="primary">点击上传</el-button>
            <template #tip>
              <div class="el-upload__tip">
                支持上传jpg/png/pdf文件，大小不超过10MB
              </div>
            </template>
          </el-upload>
          <div v-if="form.attachment_url" class="attachment-preview">
            <el-link type="primary" :href="`http://localhost:8000${form.attachment_url}`" target="_blank">
              已上传附件：{{ form.attachment_url.split('/').pop() }}
            </el-link>
          </div>
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitForm" :loading="loading">提交申请</el-button>
          <el-button @click="resetForm">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const formRef = ref(null)
const uploadRef = ref(null)
const loading = ref(false)
const leaveTypes = ref([])

const form = ref({
  leave_type_id: null,
  start_date: null,
  end_date: null,
  reason: '',
  attachment_url: ''
})

const rules = {
  leave_type_id: [
    { required: true, message: '请选择请假类型', trigger: 'change' }
  ],
  start_date: [
    { required: true, message: '请选择开始日期', trigger: 'change' }
  ],
  end_date: [
    { required: true, message: '请选择结束日期', trigger: 'change' }
  ],
  reason: [
    { required: true, message: '请输入请假原因', trigger: 'blur' },
    { min: 5, message: '请假原因至少5个字符', trigger: 'blur' }
  ]
}

const uploadUrl = computed(() => 'http://localhost:8000/api/leave/0/upload-attachment')
const uploadHeaders = computed(() => ({
  'Authorization': `Bearer ${authStore.token}`
}))

const calculateDays = computed(() => {
  if (!form.value.start_date || !form.value.end_date) return 0
  const start = new Date(form.value.start_date)
  const end = new Date(form.value.end_date)
  const diffTime = Math.abs(end - start)
  const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24)) + 1
  return diffDays
})

const loadLeaveTypes = async () => {
  try {
    const res = await api.get('/leave/types')
    leaveTypes.value = res
  } catch (error) {
    ElMessage.error('加载请假类型失败')
  }
}

const beforeUpload = (file) => {
  const isLt10M = file.size / 1024 / 1024 < 10
  if (!isLt10M) {
    ElMessage.error('文件大小不能超过10MB!')
  }
  return isLt10M
}

const handleUploadSuccess = (response) => {
  form.value.attachment_url = response.attachment_url
  ElMessage.success('附件上传成功')
}

const handleUploadError = () => {
  ElMessage.error('附件上传失败')
}

const submitForm = async () => {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    
    if (calculateDays.value <= 0) {
      ElMessage.warning('结束日期必须大于或等于开始日期')
      return
    }
    
    loading.value = true
    
    const leaveData = {
      ...form.value,
      start_date: form.value.start_date ? form.value.start_date.toISOString().split('T')[0] : null,
      end_date: form.value.end_date ? form.value.end_date.toISOString().split('T')[0] : null
    }
    
    await api.post('/leave/request', leaveData)
    
    ElMessage.success('请假申请提交成功')
    router.push('/leave')
  } catch (error) {
    if (error !== false) {
      ElMessage.error('提交失败，请重试')
    }
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  if (formRef.value) {
    formRef.value.resetFields()
  }
  form.value.attachment_url = ''
}

onMounted(() => {
  loadLeaveTypes()
})
</script>

<style scoped>
.attachment-preview {
  margin-top: 10px;
}
</style>
