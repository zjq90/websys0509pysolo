<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">提交申请</div>
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
    </div>
    
    <div class="card">
      <el-form
        ref="formRef"
        :model="formData"
        :rules="formRules"
        label-width="120px"
        style="max-width: 800px; margin: 0 auto;"
      >
        <el-form-item label="申请类型" prop="workflow_type_id">
          <el-select
            v-model="formData.workflow_type_id"
            placeholder="请选择申请类型"
            style="width: 100%"
            @change="handleTypeChange"
          >
            <el-option
              v-for="type in workflowTypes"
              :key="type.id"
              :label="type.name"
              :value="type.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="选择流程" prop="workflow_id" v-if="workflows.length > 0">
          <el-select
            v-model="formData.workflow_id"
            placeholder="请选择审批流程"
            style="width: 100%"
          >
            <el-option
              v-for="workflow in workflows"
              :key="workflow.id"
              :label="workflow.name"
              :value="workflow.id"
            >
              <span>{{ workflow.name }}</span>
              <span style="float: right; color: #8492a6; font-size: 13px">
                {{ workflow.steps.length }} 个步骤
              </span>
            </el-option>
          </el-select>
        </el-form-item>
        
        <el-form-item label="申请标题" prop="title">
          <el-input
            v-model="formData.title"
            placeholder="请输入申请标题"
          />
        </el-form-item>
        
        <el-form-item label="申请内容">
          <el-input
            v-model="formData.content.description"
            type="textarea"
            :rows="6"
            placeholder="请详细描述申请内容"
          />
        </el-form-item>
        
        <el-form-item label="开始日期">
          <el-date-picker
            v-model="formData.content.start_date"
            type="date"
            placeholder="选择开始日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item label="结束日期">
          <el-date-picker
            v-model="formData.content.end_date"
            type="date"
            placeholder="选择结束日期"
            value-format="YYYY-MM-DD"
            style="width: 100%"
          />
        </el-form-item>
        
        <el-form-item label="备注">
          <el-input
            v-model="formData.content.remarks"
            type="textarea"
            :rows="3"
            placeholder="其他需要说明的事项"
          />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            提交申请
          </el-button>
          <el-button @click="goBack">取消</el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, watch } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { workflowApi } from '@/api'

const router = useRouter()

const formRef = ref(null)
const loading = ref(false)
const workflowTypes = ref([])
const workflows = ref([])

const formData = reactive({
  workflow_type_id: null,
  workflow_id: null,
  title: '',
  content: {
    description: '',
    start_date: '',
    end_date: '',
    remarks: ''
  }
})

const formRules = {
  workflow_type_id: [
    { required: true, message: '请选择申请类型', trigger: 'change' }
  ],
  workflow_id: [
    { required: true, message: '请选择审批流程', trigger: 'change' }
  ],
  title: [
    { required: true, message: '请输入申请标题', trigger: 'blur' },
    { min: 2, max: 200, message: '标题长度在 2 到 200 个字符', trigger: 'blur' }
  ]
}

async function loadWorkflowTypes() {
  try {
    workflowTypes.value = await workflowApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadWorkflows(typeId) {
  if (!typeId) {
    workflows.value = []
    return
  }
  try {
    workflows.value = await workflowApi.getList({ workflow_type_id: typeId })
  } catch (error) {
    console.error('Load workflows error:', error)
  }
}

function handleTypeChange() {
  formData.workflow_id = null
  loadWorkflows(formData.workflow_type_id)
}

watch(() => formData.workflow_type_id, (newVal) => {
  loadWorkflows(newVal)
})

async function handleSubmit() {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    loading.value = true
    
    await workflowApi.createApplication(formData)
    ElMessage.success('申请提交成功')
    router.push('/applications')
  } catch (error) {
    console.error('Submit error:', error)
  } finally {
    loading.value = false
  }
}

function goBack() {
  router.push('/applications')
}

loadWorkflowTypes()
</script>
