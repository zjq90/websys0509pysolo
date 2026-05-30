<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">{{ isEdit ? '编辑流程' : '创建流程' }}</div>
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
        style="max-width: 900px; margin: 0 auto;"
      >
        <el-form-item label="流程类型" prop="workflow_type_id">
          <el-select
            v-model="formData.workflow_type_id"
            placeholder="请选择流程类型"
            style="width: 100%"
          >
            <el-option
              v-for="type in workflowTypes"
              :key="type.id"
              :label="type.name"
              :value="type.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="流程名称" prop="name">
          <el-input
            v-model="formData.name"
            placeholder="请输入流程名称"
          />
        </el-form-item>
        
        <el-form-item label="流程描述">
          <el-input
            v-model="formData.description"
            type="textarea"
            :rows="3"
            placeholder="请输入流程描述"
          />
        </el-form-item>
        
        <el-form-item label="设为默认">
          <el-switch v-model="formData.is_default" />
        </el-form-item>
        
        <el-divider />
        
        <div class="steps-header">
          <h3 class="section-title">审批步骤</h3>
          <el-button type="primary" size="small" @click="addStep">
            <el-icon><Plus /></el-icon>
            添加步骤
          </el-button>
        </div>
        
        <div
          v-for="(step, index) in formData.steps"
          :key="index"
          class="step-item"
        >
          <div class="step-header">
            <span class="step-order">步骤 {{ index + 1 }}</span>
            <el-button
              v-if="formData.steps.length > 1"
              type="danger"
              link
              @click="removeStep(index)"
            >
              删除
            </el-button>
          </div>
          
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item
                :label="'步骤名称'"
                :prop="`steps.${index}.step_name`"
                :rules="{ required: true, message: '请输入步骤名称', trigger: 'blur' }"
              >
                <el-input
                  v-model="step.step_name"
                  placeholder="请输入步骤名称"
                />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="审批人角色">
                <el-select
                  v-model="step.approver_role"
                  placeholder="请选择审批人角色"
                  style="width: 100%"
                >
                  <el-option label="管理员" value="admin" />
                  <el-option label="博士后" value="postdoc" />
                </el-select>
              </el-form-item>
            </el-col>
          </el-row>
          
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="审批部门">
                <el-input
                  v-model="step.approver_department"
                  placeholder="请输入审批部门（可选）"
                />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="是否可选">
                <el-switch v-model="step.is_optional" />
              </el-form-item>
            </el-col>
          </el-row>
        </div>
        
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            {{ isEdit ? '保存修改' : '创建' }}
          </el-button>
          <el-button @click="goBack">取消</el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { workflowApi } from '@/api'

const route = useRoute()
const router = useRouter()

const formRef = ref(null)
const loading = ref(false)
const workflowTypes = ref([])

const isEdit = computed(() => !!route.params.id)
const workflowId = computed(() => route.params.id)

const formData = reactive({
  workflow_type_id: null,
  name: '',
  description: '',
  is_default: false,
  steps: [
    {
      step_order: 1,
      step_name: '',
      approver_role: 'admin',
      approver_department: '',
      is_optional: false
    }
  ]
})

const formRules = {
  workflow_type_id: [
    { required: true, message: '请选择流程类型', trigger: 'change' }
  ],
  name: [
    { required: true, message: '请输入流程名称', trigger: 'blur' },
    { min: 2, max: 100, message: '长度在 2 到 100 个字符', trigger: 'blur' }
  ]
}

async function loadWorkflowTypes() {
  try {
    workflowTypes.value = await workflowApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadWorkflow() {
  if (!isEdit.value) return
  
  try {
    const data = await workflowApi.getDetail(workflowId.value)
    formData.workflow_type_id = data.workflow_type_id
    formData.name = data.name
    formData.description = data.description
    formData.is_default = data.is_default
    formData.steps = data.steps.map(step => ({
      step_order: step.step_order,
      step_name: step.step_name,
      approver_role: step.approver_role || 'admin',
      approver_department: step.approver_department || '',
      is_optional: step.is_optional || false
    }))
  } catch (error) {
    console.error('Load workflow error:', error)
  }
}

function addStep() {
  const newOrder = formData.steps.length + 1
  formData.steps.push({
    step_order: newOrder,
    step_name: '',
    approver_role: 'admin',
    approver_department: '',
    is_optional: false
  })
}

function removeStep(index) {
  formData.steps.splice(index, 1)
  formData.steps.forEach((step, i) => {
    step.step_order = i + 1
  })
}

async function handleSubmit() {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    loading.value = true
    
    const steps = formData.steps.map((step, index) => ({
      ...step,
      step_order: index + 1
    }))
    
    const submitData = {
      ...formData,
      steps
    }
    
    if (isEdit.value) {
      await workflowApi.update(workflowId.value, submitData)
      ElMessage.success('修改成功')
    } else {
      await workflowApi.create(submitData)
      ElMessage.success('创建成功')
    }
    
    router.push('/workflows')
  } catch (error) {
    console.error('Submit error:', error)
  } finally {
    loading.value = false
  }
}

function goBack() {
  router.push('/workflows')
}

onMounted(() => {
  loadWorkflowTypes().then(loadWorkflow)
})
</script>

<style scoped lang="scss">
.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin: 0;
}

.steps-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.step-item {
  padding: 20px;
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  margin-bottom: 20px;
  background-color: #fafafa;
}

.step-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
  padding-bottom: 10px;
  border-bottom: 1px dashed #e4e7ed;
}

.step-order {
  font-weight: 600;
  color: #409eff;
}
</style>
