<template>
  <div class="profile">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card>
          <div class="avatar-section">
            <el-avatar :size="120" :src="studentInfo.photo">
              {{ studentInfo.name?.charAt(0) }}
            </el-avatar>
            <h2>{{ studentInfo.name }}</h2>
            <p>{{ studentInfo.student_id }}</p>
            <el-tag type="success" v-if="studentInfo.is_paid">已缴费</el-tag>
            <el-tag type="danger" v-else>未缴费</el-tag>
          </div>
        </el-card>
      </el-col>
      <el-col :span="16">
        <el-card>
          <el-tabs v-model="activeTab">
            <el-tab-pane label="基本信息" name="basic">
              <el-descriptions :column="2" border>
                <el-descriptions-item label="学号">{{ studentInfo.student_id }}</el-descriptions-item>
                <el-descriptions-item label="姓名">{{ studentInfo.name }}</el-descriptions-item>
                <el-descriptions-item label="性别">{{ studentInfo.gender }}</el-descriptions-item>
                <el-descriptions-item label="民族">{{ studentInfo.ethnicity }}</el-descriptions-item>
                <el-descriptions-item label="政治面貌">{{ studentInfo.political_status }}</el-descriptions-item>
                <el-descriptions-item label="籍贯">{{ studentInfo.native_place }}</el-descriptions-item>
                <el-descriptions-item label="学院">{{ studentInfo.college }}</el-descriptions-item>
                <el-descriptions-item label="专业">{{ studentInfo.major }}</el-descriptions-item>
                <el-descriptions-item label="学生类型">{{ studentInfo.student_type }}</el-descriptions-item>
                <el-descriptions-item label="导师">{{ studentInfo.tutor }}</el-descriptions-item>
                <el-descriptions-item label="班级">{{ studentInfo.class_name }}</el-descriptions-item>
                <el-descriptions-item label="年级">{{ studentInfo.grade }}</el-descriptions-item>
              </el-descriptions>
            </el-tab-pane>
            <el-tab-pane label="学历信息" name="education">
              <el-button type="primary" size="small" @click="showEducationDialog = true" style="margin-bottom: 15px;">添加学历</el-button>
              <el-table :data="educationRecords" border stripe>
                <el-table-column prop="education_type" label="学历类型" width="100" />
                <el-table-column prop="school" label="学校" />
                <el-table-column prop="major" label="专业" width="150" />
                <el-table-column prop="start_date" label="开始日期" width="120" />
                <el-table-column prop="end_date" label="结束日期" width="120" />
                <el-table-column prop="degree" label="学位" width="100" />
                <el-table-column label="操作" width="100">
                  <template #default="{ row }">
                    <el-button size="small" type="danger" @click="deleteEducation(row.id)">删除</el-button>
                  </template>
                </el-table-column>
              </el-table>
            </el-tab-pane>
            <el-tab-pane label="获奖情况" name="awards">
              <el-button type="primary" size="small" @click="showAwardDialog = true" style="margin-bottom: 15px;">添加获奖</el-button>
              <el-table :data="awards" border stripe>
                <el-table-column prop="award_name" label="奖项名称" />
                <el-table-column prop="award_level" label="奖项等级" width="100" />
                <el-table-column prop="award_date" label="获奖日期" width="120" />
                <el-table-column prop="awarding_org" label="颁发单位" />
              </el-table>
            </el-tab-pane>
            <el-tab-pane label="论文情况" name="papers">
              <el-button type="primary" size="small" @click="showPaperDialog = true" style="margin-bottom: 15px;">添加论文</el-button>
              <el-table :data="papers" border stripe>
                <el-table-column prop="paper_title" label="论文标题" />
                <el-table-column prop="journal_name" label="期刊名称" width="150" />
                <el-table-column prop="paper_type" label="论文类型" width="100" />
                <el-table-column prop="publish_date" label="发表日期" width="120" />
              </el-table>
            </el-tab-pane>
          </el-tabs>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/api'

const activeTab = ref('basic')
const studentInfo = ref({})
const educationRecords = ref([])
const awards = ref([])
const papers = ref([])
const showEducationDialog = ref(false)
const showAwardDialog = ref(false)
const showPaperDialog = ref(false)

const loadStudentInfo = async () => {
  try {
    const response = await api.get('/students/my/info')
    studentInfo.value = response.data
  } catch (error) {
    ElMessage.error('加载个人信息失败')
  }
}

const loadEducationRecords = async () => {
  try {
    const response = await api.get('/profile/education')
    educationRecords.value = response.data
  } catch (error) {
    ElMessage.error('加载学历信息失败')
  }
}

const loadAwards = async () => {
  try {
    const response = await api.get('/profile/awards')
    awards.value = response.data
  } catch (error) {
    ElMessage.error('加载获奖信息失败')
  }
}

const loadPapers = async () => {
  try {
    const response = await api.get('/profile/papers')
    papers.value = response.data
  } catch (error) {
    ElMessage.error('加载论文信息失败')
  }
}

const deleteEducation = async (id) => {
  try {
    await api.delete(`/profile/education/${id}`)
    ElMessage.success('删除成功')
    loadEducationRecords()
  } catch (error) {
    ElMessage.error('删除失败')
  }
}

onMounted(() => {
  loadStudentInfo()
  loadEducationRecords()
  loadAwards()
  loadPapers()
})
</script>

<style scoped>
.avatar-section {
  text-align: center;
  padding: 20px 0;
}

.avatar-section h2 {
  margin: 15px 0 5px;
  font-size: 24px;
  color: #303133;
}

.avatar-section p {
  color: #909399;
  margin-bottom: 15px;
}
</style>
