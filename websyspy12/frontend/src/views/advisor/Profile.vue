<template>
  <div class="container">
    <div class="page-header">
      <h2>个人资料</h2>
    </div>
    
    <div class="page-content">
      <el-card>
        <template #header>
          <div style="display: flex; justify-content: space-between; align-items: center;">
            <span>基本信息</span>
            <el-button v-if="!editing" type="primary" @click="startEdit">编辑</el-button>
          </div>
        </template>

        <el-descriptions :column="2" border v-if="!editing">
          <el-descriptions-item label="工号">{{ profile.employee_id }}</el-descriptions-item>
          <el-descriptions-item label="姓名">{{ profile.real_name }}</el-descriptions-item>
          <el-descriptions-item label="性别">{{ profile.gender }}</el-descriptions-item>
          <el-descriptions-item label="出生日期">{{ formatDate(profile.birth_date) }}</el-descriptions-item>
          <el-descriptions-item label="电话">{{ profile.phone }}</el-descriptions-item>
          <el-descriptions-item label="邮箱">{{ profile.email }}</el-descriptions-item>
          <el-descriptions-item label="部门">{{ profile.department }}</el-descriptions-item>
          <el-descriptions-item label="职称">{{ profile.title }}</el-descriptions-item>
          <el-descriptions-item label="学历">{{ profile.education }}</el-descriptions-item>
          <el-descriptions-item label="学位">{{ profile.degree }}</el-descriptions-item>
          <el-descriptions-item label="身份证号">{{ profile.id_card }}</el-descriptions-item>
          <el-descriptions-item label="民族">{{ profile.ethnicity }}</el-descriptions-item>
          <el-descriptions-item label="政治面貌">{{ profile.political_status }}</el-descriptions-item>
          <el-descriptions-item label="婚姻状况">{{ profile.marital_status }}</el-descriptions-item>
          <el-descriptions-item label="毕业院校">{{ profile.graduation_school }}</el-descriptions-item>
          <el-descriptions-item label="毕业时间">{{ formatDate(profile.graduation_date) }}</el-descriptions-item>
          <el-descriptions-item label="所学专业">{{ profile.major }}</el-descriptions-item>
          <el-descriptions-item label="参加工作时间">{{ formatDate(profile.work_date) }}</el-descriptions-item>
          <el-descriptions-item label="研究方向" :span="2">{{ profile.research_direction }}</el-descriptions-item>
          <el-descriptions-item label="主要学术成就" :span="2">{{ profile.achievements || '无' }}</el-descriptions-item>
          <el-descriptions-item label="在研项目" :span="2">{{ profile.research_projects || '无' }}</el-descriptions-item>
        </el-descriptions>

        <el-form :model="form" :rules="rules" ref="formRef" label-width="120px" v-else>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="工号" prop="employee_id">
                <el-input v-model="form.employee_id" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="姓名" prop="real_name">
                <el-input v-model="form.real_name" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="性别" prop="gender">
                <el-radio-group v-model="form.gender">
                  <el-radio value="男">男</el-radio>
                  <el-radio value="女">女</el-radio>
                </el-radio-group>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="出生日期" prop="birth_date">
                <el-date-picker v-model="form.birth_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="电话" prop="phone">
                <el-input v-model="form.phone" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="邮箱" prop="email">
                <el-input v-model="form.email" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="部门" prop="department">
                <el-input v-model="form.department" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="职称" prop="title">
                <el-input v-model="form.title" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="学历" prop="education">
                <el-select v-model="form.education" style="width: 100%;">
                  <el-option label="本科" value="本科" />
                  <el-option label="硕士" value="硕士" />
                  <el-option label="博士" value="博士" />
                  <el-option label="博士后" value="博士后" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="学位" prop="degree">
                <el-select v-model="form.degree" style="width: 100%;">
                  <el-option label="学士" value="学士" />
                  <el-option label="硕士" value="硕士" />
                  <el-option label="博士" value="博士" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="身份证号" prop="id_card">
                <el-input v-model="form.id_card" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="民族" prop="ethnicity">
                <el-input v-model="form.ethnicity" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="政治面貌" prop="political_status">
                <el-select v-model="form.political_status" style="width: 100%;">
                  <el-option label="中共党员" value="中共党员" />
                  <el-option label="中共预备党员" value="中共预备党员" />
                  <el-option label="共青团员" value="共青团员" />
                  <el-option label="群众" value="群众" />
                  <el-option label="民主党派" value="民主党派" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="婚姻状况" prop="marital_status">
                <el-select v-model="form.marital_status" style="width: 100%;">
                  <el-option label="未婚" value="未婚" />
                  <el-option label="已婚" value="已婚" />
                  <el-option label="离异" value="离异" />
                  <el-option label="丧偶" value="丧偶" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="毕业院校" prop="graduation_school">
                <el-input v-model="form.graduation_school" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="毕业时间" prop="graduation_date">
                <el-date-picker v-model="form.graduation_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="所学专业" prop="major">
                <el-input v-model="form.major" />
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="参加工作时间" prop="work_date">
                <el-date-picker v-model="form.work_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
              </el-form-item>
            </el-col>
            <el-col :span="24">
              <el-form-item label="研究方向" prop="research_direction">
                <el-input v-model="form.research_direction" type="textarea" :rows="2" />
              </el-form-item>
            </el-col>
            <el-col :span="24">
              <el-form-item label="主要学术成就" prop="achievements">
                <el-input v-model="form.achievements" type="textarea" :rows="3" />
              </el-form-item>
            </el-col>
            <el-col :span="24">
              <el-form-item label="在研项目" prop="research_projects">
                <el-input v-model="form.research_projects" type="textarea" :rows="3" />
              </el-form-item>
            </el-col>
          </el-row>
          <div style="text-align: right;">
            <el-button @click="cancelEdit">取消</el-button>
            <el-button type="primary" @click="saveProfile">保存</el-button>
          </div>
        </el-form>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { advisorAPI } from '@/api'
import dayjs from 'dayjs'

const editing = ref(false)
const formRef = ref(null)
const profile = ref({})

const form = reactive({
  employee_id: '',
  real_name: '',
  gender: '男',
  birth_date: '',
  phone: '',
  email: '',
  department: '',
  title: '',
  education: '',
  degree: '',
  id_card: '',
  ethnicity: '',
  political_status: '',
  marital_status: '',
  graduation_school: '',
  graduation_date: '',
  major: '',
  work_date: '',
  research_direction: '',
  achievements: '',
  research_projects: ''
})

const rules = {
  real_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  employee_id: [{ required: true, message: '请输入工号', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入电话', trigger: 'blur' }],
  email: [{ required: true, message: '请输入邮箱', trigger: 'blur' }]
}

onMounted(() => {
  loadProfile()
})

async function loadProfile() {
  try {
    const data = await advisorAPI.getAdvisorProfile()
    profile.value = data
    Object.assign(form, data)
  } catch (error) {
    console.error('加载个人资料失败:', error)
  }
}

function startEdit() {
  Object.assign(form, profile.value)
  editing.value = true
}

function cancelEdit() {
  editing.value = false
}

async function saveProfile() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await advisorAPI.updateAdvisorProfile(form)
        ElMessage.success('保存成功')
        profile.value = { ...form }
        editing.value = false
      } catch (error) {
        ElMessage.error('保存失败')
      }
    }
  })
}

function formatDate(date) {
  return date ? dayjs(date).format('YYYY-MM-DD') : '-'
}
</script>
