<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">创建会议</h2>
    </div>
    
    <el-card>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="120px" style="max-width: 700px;">
        <el-form-item label="会议名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入会议名称" />
        </el-form-item>
        
        <el-form-item label="会议描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="3" placeholder="请输入会议描述" />
        </el-form-item>
        
        <el-form-item label="会议地点" prop="location">
          <el-input v-model="form.location" placeholder="请输入会议地点" />
        </el-form-item>
        
        <el-form-item label="开始时间" prop="start_time">
          <el-date-picker
            v-model="form.start_time"
            type="datetime"
            placeholder="选择开始时间"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="结束时间" prop="end_time">
          <el-date-picker
            v-model="form.end_time"
            type="datetime"
            placeholder="选择结束时间"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="打卡开始时间" prop="checkin_start">
          <el-date-picker
            v-model="form.checkin_start"
            type="datetime"
            placeholder="选择开始打卡时间"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="打卡结束时间" prop="checkin_end">
          <el-date-picker
            v-model="form.checkin_end"
            type="datetime"
            placeholder="选择结束打卡时间"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="迟到判定">
          <el-input-number v-model="form.late_minutes" :min="0" :step="5" />
          <span style="margin-left: 10px;">分钟后算迟到</span>
        </el-form-item>
        
        <el-form-item label="缺勤判定">
          <el-input-number v-model="form.absence_minutes" :min="0" :step="10" />
          <span style="margin-left: 10px;">分钟后算缺勤</span>
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="submitForm" :loading="loading">提交</el-button>
          <el-button @click="resetForm">重置</el-button>
          <el-button @click="goBack">返回</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

const router = useRouter()
const formRef = ref(null)
const loading = ref(false)

const form = ref({
  name: '',
  description: '',
  location: '',
  latitude: 39.9042,
  longitude: 116.4074,
  radius: 100,
  start_time: null,
  end_time: null,
  checkin_start: null,
  checkin_end: null,
  late_minutes: 15,
  absence_minutes: 30
})

const rules = {
  name: [{ required: true, message: '请输入会议名称', trigger: 'blur' }],
  location: [{ required: true, message: '请输入会议地点', trigger: 'blur' }],
  start_time: [{ required: true, message: '请选择开始时间', trigger: 'change' }],
  end_time: [{ required: true, message: '请选择结束时间', trigger: 'change' }],
  checkin_start: [{ required: true, message: '请选择打卡开始时间', trigger: 'change' }],
  checkin_end: [{ required: true, message: '请选择打卡结束时间', trigger: 'change' }]
}

const submitForm = async () => {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    loading.value = true
    
    const data = { ...form.value }
    if (data.start_time) {
      data.start_time = data.start_time.toISOString()
    }
    if (data.end_time) {
      data.end_time = data.end_time.toISOString()
    }
    if (data.checkin_start) {
      data.checkin_start = data.checkin_start.toISOString()
    }
    if (data.checkin_end) {
      data.checkin_end = data.checkin_end.toISOString()
    }
    
    await api.post('/meetings', data)
    ElMessage.success('会议创建成功')
    router.push('/meetings')
  } catch (error) {
    if (error !== false) {
      ElMessage.error('创建失败，请重试')
    }
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  if (formRef.value) {
    formRef.value.resetFields()
  }
}

const goBack = () => {
  router.back()
}
</script>
