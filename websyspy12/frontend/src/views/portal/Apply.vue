<template>
  <div class="apply-container">
    <div class="apply-header">
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
      <h2>提交博士后报名申请</h2>
      <div></div>
    </div>

    <div class="apply-content">
      <div class="apply-form-wrapper">
        <el-card v-if="selectedPlan">
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span>
                <el-tag :type="selectedPlan.type === 'mobile' ? 'primary' : 'success'" style="margin-right: 12px;">
                  {{ selectedPlan.type === 'mobile' ? '流动站' : '工作站' }}
                </el-tag>
                {{ selectedPlan.plan_name }}
              </span>
              <span style="color: #909399;">{{ selectedPlan.year }}年</span>
            </div>
          </template>
          <el-descriptions :column="2" size="small">
            <el-descriptions-item label="计划名额">{{ selectedPlan.quota }}人</el-descriptions-item>
            <el-descriptions-item label="报名时间">
              {{ formatDate(selectedPlan.start_date) }} 至 {{ formatDate(selectedPlan.end_date) }}
            </el-descriptions-item>
            <el-descriptions-item label="招录导师">
              <el-tag v-for="a in selectedPlan.advisors?.slice(0, 3)" :key="a.id" size="small" style="margin-right: 6px;">
                {{ a.name }}
              </el-tag>
            </el-descriptions-item>
          </el-descriptions>
        </el-card>

        <el-card style="margin-top: 20px;">
          <template #header>
            <span>选择招录导师</span>
          </template>
          <el-radio-group v-model="form.recruitment_id" style="width: 100%;">
            <div v-for="rec in recruitments" :key="rec.id" class="advisor-option">
              <el-radio :value="rec.id">
                <div class="advisor-info">
                  <div class="advisor-name">{{ rec.advisor_name }}</div>
                  <div class="advisor-detail">
                    <span>{{ rec.department }}</span>
                    <span>{{ rec.subject }}</span>
                    <span>拟招收名额：{{ rec.quota }}人</span>
                  </div>
                  <div class="advisor-research">研究方向：{{ rec.research_direction }}</div>
                </div>
              </el-radio>
            </div>
            <div v-if="recruitments.length === 0" style="text-align: center; padding: 20px; color: #909399;">
              暂无招录导师信息
            </div>
          </el-radio-group>
        </el-card>

        <el-card style="margin-top: 20px;">
          <template #header>
            <span>填写个人信息</span>
          </template>
          <el-form :model="form" :rules="rules" ref="formRef" label-width="120px">
            <el-row :gutter="20">
              <el-col :span="12">
                <el-form-item label="姓名" prop="student_name">
                  <el-input v-model="form.student_name" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="工号" prop="student_employee_id">
                  <el-input v-model="form.student_employee_id" />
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
                <el-form-item label="身份证号" prop="id_card">
                  <el-input v-model="form.id_card" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="联系电话" prop="phone">
                  <el-input v-model="form.phone" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="电子邮箱" prop="email">
                  <el-input v-model="form.email" />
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
                <el-form-item label="最高学历" prop="education">
                  <el-select v-model="form.education" style="width: 100%;">
                    <el-option label="本科" value="本科" />
                    <el-option label="硕士" value="硕士" />
                    <el-option label="博士" value="博士" />
                    <el-option label="博士后" value="博士后" />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="最高学位" prop="degree">
                  <el-select v-model="form.degree" style="width: 100%;">
                    <el-option label="学士" value="学士" />
                    <el-option label="硕士" value="硕士" />
                    <el-option label="博士" value="博士" />
                  </el-select>
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="毕业院校" prop="graduation_school">
                  <el-input v-model="form.graduation_school" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="所学专业" prop="major">
                  <el-input v-model="form.major" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="毕业时间" prop="graduation_date">
                  <el-date-picker v-model="form.graduation_date" type="date" value-format="YYYY-MM-DD" style="width: 100%;" />
                </el-form-item>
              </el-col>
              <el-col :span="12">
                <el-form-item label="研究方向" prop="research_direction">
                  <el-input v-model="form.research_direction" />
                </el-form-item>
              </el-col>
              <el-col :span="24">
                <el-form-item label="进站前科研成果" prop="research_achievements">
                  <el-input v-model="form.research_achievements" type="textarea" :rows="4" placeholder="请详细描述您的科研成果、发表论文、专利等" />
                </el-form-item>
              </el-col>
              <el-col :span="24">
                <el-form-item label="个人简介" prop="bio">
                  <el-input v-model="form.bio" type="textarea" :rows="3" placeholder="请简要介绍您的个人经历和研究背景" />
                </el-form-item>
              </el-col>
              <el-col :span="24">
                <el-form-item label="附件材料">
                  <el-upload
                    :action="uploadUrl"
                    :headers="uploadHeaders"
                    :file-list="fileList"
                    :on-success="handleUploadSuccess"
                    :before-remove="beforeRemove"
                    :on-preview="handlePreview"
                    multiple
                    list-type="text"
                  >
                    <el-button type="primary" size="small">
                      <el-icon><Upload /></el-icon>
                      上传附件
                    </el-button>
                    <template #tip>
                      <div style="color: #909399; font-size: 12px; margin-top: 8px;">
                        请上传以下材料：身份证、学历学位证书、论文成果、获奖证书等（PDF、Word、图片格式，单个文件不超过10MB）
                      </div>
                    </template>
                  </el-upload>
                </el-form-item>
              </el-col>
            </el-row>
            <div style="text-align: right; margin-top: 20px;">
              <el-button @click="saveDraft">保存草稿</el-button>
              <el-button type="primary" @click="submitApplication">提交申请</el-button>
            </div>
          </el-form>
        </el-card>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { studentAPI, commonAPI } from '@/api'
import { useUserStore } from '@/store'
import { ArrowLeft, Upload } from '@element-plus/icons-vue'
import dayjs from 'dayjs'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

const formRef = ref(null)
const fileList = ref([])
const selectedPlan = ref(null)
const recruitments = ref([])

const uploadUrl = computed(() => commonAPI.getUploadUrl())
const uploadHeaders = computed(() => ({
  'Authorization': `Bearer ${userStore.token}`
}))

const form = reactive({
  plan_id: null,
  recruitment_id: null,
  student_name: '',
  student_employee_id: '',
  gender: '男',
  birth_date: '',
  id_card: '',
  phone: '',
  email: '',
  ethnicity: '',
  political_status: '',
  marital_status: '',
  education: '',
  degree: '',
  graduation_school: '',
  major: '',
  graduation_date: '',
  research_direction: '',
  research_achievements: '',
  bio: '',
  attachment_ids: []
})

const rules = {
  recruitment_id: [{ required: true, message: '请选择招录导师', trigger: 'change' }],
  student_name: [{ required: true, message: '请输入姓名', trigger: 'blur' }],
  student_employee_id: [{ required: true, message: '请输入工号', trigger: 'blur' }],
  gender: [{ required: true, message: '请选择性别', trigger: 'change' }],
  birth_date: [{ required: true, message: '请选择出生日期', trigger: 'change' }],
  id_card: [{ required: true, message: '请输入身份证号', trigger: 'blur' }],
  phone: [{ required: true, message: '请输入联系电话', trigger: 'blur' }],
  email: [{ required: true, message: '请输入电子邮箱', trigger: 'blur' }],
  education: [{ required: true, message: '请选择最高学历', trigger: 'change' }],
  degree: [{ required: true, message: '请选择最高学位', trigger: 'change' }],
  graduation_school: [{ required: true, message: '请输入毕业院校', trigger: 'blur' }],
  major: [{ required: true, message: '请输入所学专业', trigger: 'blur' }],
  graduation_date: [{ required: true, message: '请选择毕业时间', trigger: 'change' }],
  research_direction: [{ required: true, message: '请输入研究方向', trigger: 'blur' }]
}

onMounted(async () => {
  const planId = route.query.plan_id
  if (planId) {
    form.plan_id = parseInt(planId)
    await loadPlanDetail(planId)
    await loadRecruitments(planId)
  }
})

async function loadPlanDetail(planId) {
  try {
    const plans = await commonAPI.getPublicRecruitmentPlans({ is_published: true })
    selectedPlan.value = plans.find(p => p.id === parseInt(planId))
  } catch (error) {
    console.error('加载计划详情失败:', error)
  }
}

async function loadRecruitments(planId) {
  try {
    const data = await studentAPI.getPlanRecruitments(planId)
    recruitments.value = data
  } catch (error) {
    console.error('加载招录导师失败:', error)
  }
}

function handleUploadSuccess(response, file) {
  if (response.id) {
    form.attachment_ids.push(response.id)
    file.id = response.id
    ElMessage.success('上传成功')
  } else {
    ElMessage.error('上传失败')
  }
}

function beforeRemove(file) {
  const index = form.attachment_ids.indexOf(file.id)
  if (index > -1) {
    form.attachment_ids.splice(index, 1)
  }
  return true
}

function handlePreview(file) {
  window.open(commonAPI.getFileUrl(file.id), '_blank')
}

async function saveDraft() {
  try {
    await studentAPI.createApplication({ ...form, status: 'draft' })
    ElMessage.success('草稿已保存')
    router.push('/student/applications')
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

async function submitApplication() {
  if (!formRef.value) return
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        await studentAPI.createApplication({ ...form, status: 'pending' })
        ElMessage.success('申请提交成功')
        router.push('/student/applications')
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '提交失败')
      }
    }
  })
}

function goBack() {
  router.push('/portal')
}

function formatDate(date) {
  return dayjs(date).format('YYYY-MM-DD')
}
</script>

<style scoped>
.apply-container {
  min-height: 100vh;
  background: #f5f7fa;
}

.apply-header {
  background: #fff;
  padding: 16px 40px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.apply-header h2 {
  margin: 0;
  font-size: 20px;
}

.apply-content {
  max-width: 1000px;
  margin: 0 auto;
  padding: 30px 20px;
}

.advisor-option {
  border: 1px solid #e4e7ed;
  border-radius: 8px;
  padding: 16px;
  margin-bottom: 12px;
  transition: all 0.3s ease;
}

.advisor-option:hover {
  border-color: #409eff;
  background: #f5f7fa;
}

.advisor-info {
  display: inline-block;
  vertical-align: middle;
}

.advisor-name {
  font-weight: 600;
  font-size: 16px;
  color: #303133;
  margin-bottom: 4px;
}

.advisor-detail {
  display: flex;
  gap: 16px;
  font-size: 14px;
  color: #606266;
  margin-bottom: 4px;
}

.advisor-research {
  font-size: 13px;
  color: #909399;
}
</style>
