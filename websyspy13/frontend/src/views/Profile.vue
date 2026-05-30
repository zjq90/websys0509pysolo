<template>
  <div class="profile-page">
    <el-tabs v-model="activeTab" type="border-card">
      <el-tab-pane label="基本资料" name="basic">
        <el-form ref="profileFormRef" :model="profile" label-width="120px" style="max-width:800px">
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="工号"><el-input v-model="profile.employee_no" placeholder="请输入工号" /></el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="科室"><el-input v-model="profile.department" placeholder="请输入科室" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="性别">
                <el-select v-model="profile.gender" placeholder="请选择" style="width:100%">
                  <el-option label="男" value="男" /><el-option label="女" value="女" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="出生日期"><el-date-picker v-model="profile.birth_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="国籍"><el-input v-model="profile.nationality" placeholder="请输入国籍" /></el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="民族"><el-input v-model="profile.ethnicity" placeholder="请输入民族" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="政治面貌">
                <el-select v-model="profile.political_status" placeholder="请选择" style="width:100%">
                  <el-option label="中共党员" value="中共党员" /><el-option label="中共预备党员" value="中共预备党员" />
                  <el-option label="共青团员" value="共青团员" /><el-option label="群众" value="群众" />
                  <el-option label="民主党派" value="民主党派" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="身份证号"><el-input v-model="profile.id_card" placeholder="请输入身份证号" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="职称等级">
                <el-select v-model="profile.title_level" placeholder="请选择" style="width:100%">
                  <el-option label="助理研究员" value="助理研究员" /><el-option label="副研究员" value="副研究员" />
                  <el-option label="研究员" value="研究员" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="学科"><el-input v-model="profile.discipline" placeholder="请输入学科" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="站点类型">
                <el-select v-model="profile.station_type" placeholder="请选择" style="width:100%">
                  <el-option label="工作站" value="workstation" /><el-option label="流动站" value="mobile_station" />
                </el-select>
              </el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="研究方向"><el-input v-model="profile.research_direction" placeholder="请输入研究方向" /></el-form-item>
            </el-col>
          </el-row>
          <el-row :gutter="20">
            <el-col :span="12">
              <el-form-item label="导师姓名"><el-input v-model="profile.supervisor" placeholder="请输入导师姓名" /></el-form-item>
            </el-col>
            <el-col :span="12">
              <el-form-item label="合作导师"><el-input v-model="profile.co_supervisor" placeholder="请输入合作导师" /></el-form-item>
            </el-col>
          </el-row>
          <el-form-item>
            <el-button type="primary" @click="saveProfile">保存基本资料</el-button>
          </el-form-item>
        </el-form>
      </el-tab-pane>

      <el-tab-pane label="留学经历" name="studyAbroad">
        <div style="margin-bottom:16px">
          <el-button type="primary" @click="addStudyAbroad"><el-icon><Plus /></el-icon> 添加留学经历</el-button>
        </div>
        <el-table :data="studyAbroadList" border stripe>
          <el-table-column prop="country" label="国家" width="120" />
          <el-table-column prop="university" label="学校" width="200" />
          <el-table-column prop="start_date" label="开始日期" width="120" />
          <el-table-column prop="end_date" label="结束日期" width="120" />
          <el-table-column prop="research_topic" label="研究课题" />
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="editStudyAbroad(row)">编辑</el-button>
              <el-button size="small" type="danger" @click="handleDeleteStudyAbroad(row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <el-tab-pane label="学习经历" name="education">
        <div style="margin-bottom:16px">
          <el-button type="primary" @click="addEducation"><el-icon><Plus /></el-icon> 添加学习经历</el-button>
        </div>
        <el-table :data="educationList" border stripe>
          <el-table-column prop="school" label="学校" width="200" />
          <el-table-column prop="major" label="专业" width="150" />
          <el-table-column prop="degree" label="学位" width="120">
            <template #default="{ row }">
              {{ {bachelor:'学士',master:'硕士',doctor:'博士',postdoc:'博士后'}[row.degree] || row.degree }}
            </template>
          </el-table-column>
          <el-table-column prop="start_date" label="开始日期" width="120" />
          <el-table-column prop="end_date" label="结束日期" width="120" />
          <el-table-column prop="description" label="描述" />
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="editEducation(row)">编辑</el-button>
              <el-button size="small" type="danger" @click="handleDeleteEducation(row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <el-tab-pane label="工作经历" name="workExperience">
        <div style="margin-bottom:16px">
          <el-button type="primary" @click="addWorkExperience"><el-icon><Plus /></el-icon> 添加工作经历</el-button>
        </div>
        <el-table :data="workExperienceList" border stripe>
          <el-table-column prop="company" label="单位" width="200" />
          <el-table-column prop="position" label="职位" width="150" />
          <el-table-column prop="start_date" label="开始日期" width="120" />
          <el-table-column prop="end_date" label="结束日期" width="120" />
          <el-table-column prop="description" label="描述" />
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="editWorkExperience(row)">编辑</el-button>
              <el-button size="small" type="danger" @click="handleDeleteWorkExperience(row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <el-tab-pane label="科研项目" name="researchProject">
        <div style="margin-bottom:16px">
          <el-button type="primary" @click="addResearchProject"><el-icon><Plus /></el-icon> 添加科研项目</el-button>
        </div>
        <el-table :data="researchProjectList" border stripe>
          <el-table-column prop="project_name" label="项目名称" width="250" />
          <el-table-column prop="project_type" label="项目类型" width="120">
            <template #default="{ row }">
              <el-tag :type="{national:'danger',provincial:'warning',municipal:'',enterprise:'success',other:'info'}[row.project_type]">
                {{ {national:'国家级',provincial:'省部级',municipal:'市级',enterprise:'企业',other:'其他'}[row.project_type] || row.project_type }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="role" label="角色" width="120" />
          <el-table-column prop="funding" label="经费(万元)" width="110" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="row.status==='ongoing'?'primary':'success'">{{ row.status==='ongoing'?'进行中':'已完成' }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="editResearchProject(row)">编辑</el-button>
              <el-button size="small" type="danger" @click="handleDeleteResearchProject(row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
    </el-tabs>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px" destroy-on-close>
      <el-form :model="dialogForm" label-width="100px">
        <template v-if="dialogType === 'studyAbroad'">
          <el-form-item label="国家"><el-input v-model="dialogForm.country" /></el-form-item>
          <el-form-item label="学校"><el-input v-model="dialogForm.university" /></el-form-item>
          <el-form-item label="开始日期"><el-date-picker v-model="dialogForm.start_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="结束日期"><el-date-picker v-model="dialogForm.end_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="研究课题"><el-input v-model="dialogForm.research_topic" /></el-form-item>
          <el-form-item label="描述"><el-input v-model="dialogForm.description" type="textarea" :rows="3" /></el-form-item>
        </template>
        <template v-if="dialogType === 'education'">
          <el-form-item label="学校"><el-input v-model="dialogForm.school" /></el-form-item>
          <el-form-item label="专业"><el-input v-model="dialogForm.major" /></el-form-item>
          <el-form-item label="学位">
            <el-select v-model="dialogForm.degree" style="width:100%">
              <el-option label="学士" value="bachelor" /><el-option label="硕士" value="master" />
              <el-option label="博士" value="doctor" /><el-option label="博士后" value="postdoc" />
            </el-select>
          </el-form-item>
          <el-form-item label="开始日期"><el-date-picker v-model="dialogForm.start_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="结束日期"><el-date-picker v-model="dialogForm.end_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="描述"><el-input v-model="dialogForm.description" type="textarea" :rows="3" /></el-form-item>
        </template>
        <template v-if="dialogType === 'workExperience'">
          <el-form-item label="单位名称"><el-input v-model="dialogForm.company" /></el-form-item>
          <el-form-item label="职位"><el-input v-model="dialogForm.position" /></el-form-item>
          <el-form-item label="开始日期"><el-date-picker v-model="dialogForm.start_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="结束日期"><el-date-picker v-model="dialogForm.end_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="描述"><el-input v-model="dialogForm.description" type="textarea" :rows="3" /></el-form-item>
        </template>
        <template v-if="dialogType === 'researchProject'">
          <el-form-item label="项目名称"><el-input v-model="dialogForm.project_name" /></el-form-item>
          <el-form-item label="项目类型">
            <el-select v-model="dialogForm.project_type" style="width:100%">
              <el-option label="国家级" value="national" /><el-option label="省部级" value="provincial" />
              <el-option label="市级" value="municipal" /><el-option label="企业" value="enterprise" />
              <el-option label="其他" value="other" />
            </el-select>
          </el-form-item>
          <el-form-item label="项目级别"><el-input v-model="dialogForm.project_level" /></el-form-item>
          <el-form-item label="角色"><el-input v-model="dialogForm.role" /></el-form-item>
          <el-form-item label="经费(万元)"><el-input-number v-model="dialogForm.funding" :min="0" style="width:100%" /></el-form-item>
          <el-form-item label="开始日期"><el-date-picker v-model="dialogForm.start_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="结束日期"><el-date-picker v-model="dialogForm.end_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
          <el-form-item label="状态">
            <el-radio-group v-model="dialogForm.status">
              <el-radio value="ongoing">进行中</el-radio><el-radio value="completed">已完成</el-radio>
            </el-radio-group>
          </el-form-item>
          <el-form-item label="描述"><el-input v-model="dialogForm.description" type="textarea" :rows="3" /></el-form-item>
        </template>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveDialog">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getProfile, createProfile, updateProfile } from '../api/profile'
import { getStudyAbroad, createStudyAbroad, updateStudyAbroad, deleteStudyAbroad } from '../api/profile'
import { getEducation, createEducation, updateEducation, deleteEducation } from '../api/profile'
import { getWorkExperience, createWorkExperience, updateWorkExperience, deleteWorkExperience } from '../api/profile'
import { getResearchProjects, createResearchProject, updateResearchProject, deleteResearchProject } from '../api/profile'

const user = computed(() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })
const activeTab = ref('basic')
const profile = ref({})
const studyAbroadList = ref([])
const educationList = ref([])
const workExperienceList = ref([])
const researchProjectList = ref([])

const dialogVisible = ref(false)
const dialogType = ref('')
const dialogTitle = ref('')
const dialogForm = ref({})
const editingId = ref(null)

const loadProfile = async () => {
  try {
    profile.value = await getProfile(user.value.id)
  } catch {
    profile.value = {}
  }
}

const saveProfile = async () => {
  try {
    if (profile.value.id) {
      await updateProfile(user.value.id, profile.value)
    } else {
      profile.value = await createProfile(user.value.id, profile.value)
    }
    ElMessage.success('保存成功')
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

const loadStudyAbroad = async () => {
  try { studyAbroadList.value = await getStudyAbroad(user.value.id) } catch { studyAbroadList.value = [] }
}
const loadEducation = async () => {
  try { educationList.value = await getEducation(user.value.id) } catch { educationList.value = [] }
}
const loadWorkExperience = async () => {
  try { workExperienceList.value = await getWorkExperience(user.value.id) } catch { workExperienceList.value = [] }
}
const loadResearchProjects = async () => {
  try { researchProjectList.value = await getResearchProjects(user.value.id) } catch { researchProjectList.value = [] }
}

const addStudyAbroad = () => { dialogType.value = 'studyAbroad'; dialogTitle.value = '添加留学经历'; dialogForm.value = {}; editingId.value = null; dialogVisible.value = true }
const editStudyAbroad = (row) => { dialogType.value = 'studyAbroad'; dialogTitle.value = '编辑留学经历'; dialogForm.value = { ...row }; editingId.value = row.id; dialogVisible.value = true }
const addEducation = () => { dialogType.value = 'education'; dialogTitle.value = '添加学习经历'; dialogForm.value = {}; editingId.value = null; dialogVisible.value = true }
const editEducation = (row) => { dialogType.value = 'education'; dialogTitle.value = '编辑学习经历'; dialogForm.value = { ...row }; editingId.value = row.id; dialogVisible.value = true }
const addWorkExperience = () => { dialogType.value = 'workExperience'; dialogTitle.value = '添加工作经历'; dialogForm.value = {}; editingId.value = null; dialogVisible.value = true }
const editWorkExperience = (row) => { dialogType.value = 'workExperience'; dialogTitle.value = '编辑工作经历'; dialogForm.value = { ...row }; editingId.value = row.id; dialogVisible.value = true }
const addResearchProject = () => { dialogType.value = 'researchProject'; dialogTitle.value = '添加科研项目'; dialogForm.value = { status: 'ongoing' }; editingId.value = null; dialogVisible.value = true }
const editResearchProject = (row) => { dialogType.value = 'researchProject'; dialogTitle.value = '编辑科研项目'; dialogForm.value = { ...row }; editingId.value = row.id; dialogVisible.value = true }

const handleDeleteStudyAbroad = async (id) => {
  await ElMessageBox.confirm('确定删除该留学经历?', '提示', { type: 'warning' })
  await deleteStudyAbroad(id); ElMessage.success('删除成功'); loadStudyAbroad()
}
const handleDeleteEducation = async (id) => {
  await ElMessageBox.confirm('确定删除该学习经历?', '提示', { type: 'warning' })
  await deleteEducation(id); ElMessage.success('删除成功'); loadEducation()
}
const handleDeleteWorkExperience = async (id) => {
  await ElMessageBox.confirm('确定删除该工作经历?', '提示', { type: 'warning' })
  await deleteWorkExperience(id); ElMessage.success('删除成功'); loadWorkExperience()
}
const handleDeleteResearchProject = async (id) => {
  await ElMessageBox.confirm('确定删除该科研项目?', '提示', { type: 'warning' })
  await deleteResearchProject(id); ElMessage.success('删除成功'); loadResearchProjects()
}

const saveDialog = async () => {
  try {
    const uid = user.value.id
    if (dialogType.value === 'studyAbroad') {
      if (editingId.value) await updateStudyAbroad(editingId.value, dialogForm.value)
      else await createStudyAbroad(uid, dialogForm.value)
      loadStudyAbroad()
    } else if (dialogType.value === 'education') {
      if (editingId.value) await updateEducation(editingId.value, dialogForm.value)
      else await createEducation(uid, dialogForm.value)
      loadEducation()
    } else if (dialogType.value === 'workExperience') {
      if (editingId.value) await updateWorkExperience(editingId.value, dialogForm.value)
      else await createWorkExperience(uid, dialogForm.value)
      loadWorkExperience()
    } else if (dialogType.value === 'researchProject') {
      if (editingId.value) await updateResearchProject(editingId.value, dialogForm.value)
      else await createResearchProject(uid, dialogForm.value)
      loadResearchProjects()
    }
    dialogVisible.value = false
    ElMessage.success('保存成功')
  } catch (e) {
    ElMessage.error(e.response?.data?.detail || '保存失败')
  }
}

onMounted(() => { loadProfile(); loadStudyAbroad(); loadEducation(); loadWorkExperience(); loadResearchProjects() })
</script>

<style scoped>
.profile-page { background: #fff; border-radius: 8px; padding: 20px; }
</style>
