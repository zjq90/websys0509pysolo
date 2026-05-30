<template>
  <div class="page-container">
    <div class="page-header">
      <h2>提交报名申请</h2>
      <el-button type="primary" @click="submitApplication">提交申请</el-button>
    </div>

    <el-steps :active="activeStep" finish-status="success" style="margin-bottom: 30px;">
      <el-step title="基本信息" />
      <el-step title="科研成果" />
      <el-step title="上传材料" />
    </el-steps>

    <el-card v-show="activeStep === 0">
      <h3 style="margin-bottom: 20px;">基本信息</h3>
      <el-form :model="form" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="姓名">
              <el-input v-model="form.real_name" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学号">
              <el-input v-model="form.employee_id" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="邮箱">
              <el-input v-model="form.email" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="电话">
              <el-input v-model="form.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="性别">
              <el-select v-model="form.gender" placeholder="请选择性别">
                <el-option label="男" value="男" />
                <el-option label="女" value="女" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="身份证号">
              <el-input v-model="form.id_card" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="毕业院校">
              <el-input v-model="form.graduation_school" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="毕业专业">
              <el-input v-model="form.graduation_major" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-form-item style="text-align: right;">
          <el-button type="primary" @click="nextStep">下一步</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card v-show="activeStep === 1">
      <h3 style="margin-bottom: 20px;">科研成果</h3>
      <el-form label-width="120px">
        <el-form-item label="发表论文">
          <el-input
            v-model="form.papers"
            type="textarea"
            :rows="4"
            placeholder="请列出您发表的论文，格式：论文名称，期刊，年份"
          />
        </el-form-item>
        <el-form-item label="参与项目">
          <el-input
            v-model="form.projects"
            type="textarea"
            :rows="4"
            placeholder="请列出您参与的科研项目"
          />
        </el-form-item>
        <el-form-item label="专利成果">
          <el-input
            v-model="form.patents"
            type="textarea"
            :rows="3"
            placeholder="请列出您的专利成果"
          />
        </el-form-item>
        <el-form-item label="获奖情况">
          <el-input
            v-model="form.awards"
            type="textarea"
            :rows="3"
            placeholder="请列出您的获奖情况"
          />
        </el-form-item>
        <el-form-item style="text-align: right;">
          <el-button @click="prevStep">上一步</el-button>
          <el-button type="primary" @click="nextStep">下一步</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card v-show="activeStep === 2">
      <h3 style="margin-bottom: 20px;">上传材料</h3>
      <el-form label-width="120px">
        <el-form-item label="简历">
          <el-upload
            :action="uploadUrl"
            :on-success="(res, file) => handleUploadSuccess(res, file, 'resume')"
            :on-remove="() => handleRemove('resume')"
            :limit="1"
            accept=".pdf,.doc,.docx"
          >
            <el-button type="primary">上传简历</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 pdf/doc/docx 格式</div>
            </template>
          </el-upload>
        </el-form-item>
        <el-form-item label="学历证明">
          <el-upload
            :action="uploadUrl"
            :on-success="(res, file) => handleUploadSuccess(res, file, 'degree')"
            :on-remove="() => handleRemove('degree')"
            :limit="1"
            accept=".pdf,.jpg,.png"
          >
            <el-button type="primary">上传学历证明</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 pdf/jpg/png 格式</div>
            </template>
          </el-upload>
        </el-form-item>
        <el-form-item label="成绩单">
          <el-upload
            :action="uploadUrl"
            :on-success="(res, file) => handleUploadSuccess(res, file, 'transcript')"
            :on-remove="() => handleRemove('transcript')"
            :limit="1"
            accept=".pdf,.jpg,.png"
          >
            <el-button type="primary">上传成绩单</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 pdf/jpg/png 格式</div>
            </template>
          </el-upload>
        </el-form-item>
        <el-form-item label="推荐信">
          <el-upload
            :action="uploadUrl"
            :on-success="(res, file) => handleUploadSuccess(res, file, 'recommendation')"
            :on-remove="() => handleRemove('recommendation')"
            :limit="1"
            accept=".pdf,.doc,.docx"
          >
            <el-button type="primary">上传推荐信</el-button>
            <template #tip>
              <div class="el-upload__tip">支持 pdf/doc/docx 格式</div>
            </template>
          </el-upload>
        </el-form-item>
        <el-form-item label="其他材料">
          <el-upload
            :action="uploadUrl"
            :on-success="handleOtherUploadSuccess"
            :on-remove="handleOtherRemove"
            multiple
            accept=".pdf,.doc,.docx,.jpg,.png"
          >
            <el-button type="primary">上传其他材料</el-button>
            <template #tip>
              <div class="el-upload__tip">可上传多个文件</div>
            </template>
          </el-upload>
        </el-form-item>
        <el-form-item style="text-align: right;">
          <el-button @click="prevStep">上一步</el-button>
          <el-button type="primary" @click="submitApplication">提交申请</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { studentApi } from '@/api'

const route = useRoute()
const router = useRouter()
const activeStep = ref(0)
const uploadUrl = '/api/student/upload'

const form = ref({
  plan_id: null,
  recruitment_id: null,
  real_name: '',
  employee_id: '',
  email: '',
  phone: '',
  gender: '',
  id_card: '',
  graduation_school: '',
  graduation_major: '',
  papers: '',
  projects: '',
  patents: '',
  awards: '',
  attachments: []
})

const nextStep = () => {
  activeStep.value++
}

const prevStep = () => {
  activeStep.value--
}

const handleUploadSuccess = (res, file, type) => {
  form.value.attachments.push({
    type,
    file_name: file.name,
    file_path: res.data?.path || ''
  })
  ElMessage.success('上传成功')
}

const handleRemove = (type) => {
  form.value.attachments = form.value.attachments.filter(a => a.type !== type)
}

const handleOtherUploadSuccess = (res, file) => {
  form.value.attachments.push({
    type: 'other',
    file_name: file.name,
    file_path: res.data?.path || ''
  })
  ElMessage.success('上传成功')
}

const handleOtherRemove = (file) => {
  form.value.attachments = form.value.attachments.filter(
    a => a.file_name !== file.name
  )
}

const submitApplication = async () => {
  try {
    form.value.plan_id = route.query.plan_id
    form.value.recruitment_id = route.query.recruitment_id
    await studentApi.createApplication(form.value)
    ElMessage.success('申请提交成功')
    router.push('/student/applications')
  } catch (error) {
    ElMessage.error('提交失败')
  }
}

onMounted(() => {
})
</script>
