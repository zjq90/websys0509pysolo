<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">{{ isEdit ? '编辑成果' : '添加成果' }}</div>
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
        <el-form-item label="成果类型" prop="achievement_type_id">
          <el-select
            v-model="formData.achievement_type_id"
            placeholder="请选择成果类型"
            style="width: 100%"
            @change="handleTypeChange"
          >
            <el-option
              v-for="type in achievementTypes"
              :key="type.id"
              :label="type.name"
              :value="type.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="成果标题" prop="title">
          <el-input
            v-model="formData.title"
            placeholder="请输入成果标题"
          />
        </el-form-item>
        
        <template v-if="currentType">
          <el-form-item
            v-for="(field, key) in currentType.fields"
            :key="key"
            :label="field.label"
            :prop="`content.${key}`"
          >
            <template v-if="field.type === 'text'">
              <el-input
                v-model="formData.content[key]"
                :placeholder="`请输入${field.label}`"
              />
            </template>
            <template v-else-if="field.type === 'number'">
              <el-input-number
                v-model="formData.content[key]"
                :placeholder="`请输入${field.label}`"
                style="width: 100%"
              />
            </template>
            <template v-else-if="field.type === 'textarea'">
              <el-input
                v-model="formData.content[key]"
                type="textarea"
                :rows="4"
                :placeholder="`请输入${field.label}`"
              />
            </template>
            <template v-else-if="field.type === 'date'">
              <el-date-picker
                v-model="formData.content[key]"
                type="date"
                :placeholder="`请选择${field.label}`"
                value-format="YYYY-MM-DD"
                style="width: 100%"
              />
            </template>
            <template v-else-if="field.type === 'select'">
              <el-select
                v-model="formData.content[key]"
                :placeholder="`请选择${field.label}`"
                style="width: 100%"
              >
                <el-option
                  v-for="option in field.options"
                  :key="option"
                  :label="option"
                  :value="option"
                />
              </el-select>
            </template>
          </el-form-item>
        </template>
        
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">
            {{ isEdit ? '保存修改' : '保存' }}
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
import { achievementApi } from '@/api'

const route = useRoute()
const router = useRouter()

const formRef = ref(null)
const loading = ref(false)
const achievementTypes = ref([])

const isEdit = computed(() => !!route.params.id)
const achievementId = computed(() => route.params.id)

const formData = reactive({
  achievement_type_id: null,
  title: '',
  content: {}
})

const currentType = computed(() => {
  if (!formData.achievement_type_id) return null
  return achievementTypes.value.find(t => t.id === formData.achievement_type_id)
})

const formRules = computed(() => {
  const rules = {
    achievement_type_id: [
      { required: true, message: '请选择成果类型', trigger: 'change' }
    ],
    title: [
      { required: true, message: '请输入成果标题', trigger: 'blur' },
      { min: 2, max: 200, message: '标题长度在 2 到 200 个字符', trigger: 'blur' }
    ]
  }
  
  if (currentType.value) {
    Object.entries(currentType.value.fields).forEach(([key, field]) => {
      if (field.required) {
        rules[`content.${key}`] = [
          { required: true, message: `请输入${field.label}`, trigger: 'blur' }
        ]
      }
    })
  }
  
  return rules
})

async function loadAchievementTypes() {
  try {
    achievementTypes.value = await achievementApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadAchievement() {
  if (!isEdit.value) return
  
  try {
    const data = await achievementApi.getDetail(achievementId.value)
    formData.achievement_type_id = data.achievement_type_id
    formData.title = data.title
    formData.content = { ...data.content }
  } catch (error) {
    console.error('Load achievement error:', error)
  }
}

function handleTypeChange() {
  formData.content = {}
}

async function handleSubmit() {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    loading.value = true
    
    if (isEdit.value) {
      await achievementApi.update(achievementId.value, formData)
      ElMessage.success('修改成功')
    } else {
      await achievementApi.create(formData)
      ElMessage.success('添加成功')
    }
    
    router.push('/achievements')
  } catch (error) {
    console.error('Submit error:', error)
  } finally {
    loading.value = false
  }
}

function goBack() {
  router.push('/achievements')
}

onMounted(() => {
  loadAchievementTypes().then(loadAchievement)
})
</script>
