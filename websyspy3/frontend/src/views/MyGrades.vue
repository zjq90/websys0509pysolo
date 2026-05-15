<template>
  <div class="my-grades-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>我的成绩</span>
        </div>
      </template>
      
      <el-row :gutter="20" style="margin-bottom: 20px">
        <el-col :span="6">
          <el-select v-model="filters.semester" placeholder="选择学期" clearable style="width: 100%" @change="loadGrades">
            <el-option label="2024春季" value="2024春季" />
            <el-option label="2024秋季" value="2024秋季" />
            <el-option label="2025春季" value="2025春季" />
          </el-select>
        </el-col>
      </el-row>
      
      <el-table :data="grades" style="width: 100%" v-loading="loading">
        <el-table-column prop="course.code" label="课程代码" width="120">
          <template #default="{ row }">
            {{ row.course?.code }}
          </template>
        </el-table-column>
        <el-table-column prop="course.name" label="课程名称" width="200">
          <template #default="{ row }">
            {{ row.course?.name }}
          </template>
        </el-table-column>
        <el-table-column prop="course.credits" label="学分" width="80">
          <template #default="{ row }">
            {{ row.course?.credits }}
          </template>
        </el-table-column>
        <el-table-column prop="course.course_type" label="课程类型" width="100">
          <template #default="{ row }">
            {{ row.course?.course_type }}
          </template>
        </el-table-column>
        <el-table-column prop="semester" label="学期" width="100" />
        <el-table-column prop="score" label="分数" width="100">
          <template #default="{ row }">
            <el-tag :type="getScoreType(row.score)">
              {{ row.score || '-' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="grade_level" label="等级" width="100">
          <template #default="{ row }">
            {{ row.grade_level || getGradeLevel(row.score) }}
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
      </el-table>
      
      <el-divider />
      
      <div class="statistics">
        <h4>成绩统计</h4>
        <el-row :gutter="20">
          <el-col :span="6">
            <div class="stat-item">
              <div class="stat-label">已修课程</div>
              <div class="stat-value">{{ totalCourses }} 门</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="stat-item">
              <div class="stat-label">已获学分</div>
              <div class="stat-value">{{ totalCredits }} 学分</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="stat-item">
              <div class="stat-label">平均成绩</div>
              <div class="stat-value">{{ averageScore.toFixed(1) }} 分</div>
            </div>
          </el-col>
          <el-col :span="6">
            <div class="stat-item">
              <div class="stat-label">GPA</div>
              <div class="stat-value">{{ gpa.toFixed(2) }}</div>
            </div>
          </el-col>
        </el-row>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const loading = ref(false)
const grades = ref([])

const filters = reactive({
  semester: ''
})

const getScoreType = (score) => {
  if (!score) return 'info'
  if (score >= 90) return 'success'
  if (score >= 60) return 'warning'
  return 'danger'
}

const getGradeLevel = (score) => {
  if (!score) return '-'
  if (score >= 90) return 'A'
  if (score >= 80) return 'B'
  if (score >= 70) return 'C'
  if (score >= 60) return 'D'
  return 'F'
}

const getStatusType = (status) => {
  const typeMap = {
    pending: 'info',
    confirmed: 'warning',
    published: 'success'
  }
  return typeMap[status] || 'info'
}

const getStatusText = (status) => {
  const textMap = {
    pending: '待确认',
    confirmed: '已确认',
    published: '已发布'
  }
  return textMap[status] || status
}

const totalCourses = computed(() => grades.value.filter(g => g.score >= 60).length)

const totalCredits = computed(() => {
  return grades.value
    .filter(g => g.score >= 60)
    .reduce((sum, g) => sum + (g.course?.credits || 0), 0)
})

const averageScore = computed(() => {
  const validGrades = grades.value.filter(g => g.score !== null && g.score !== undefined)
  if (validGrades.length === 0) return 0
  const sum = validGrades.reduce((s, g) => s + g.score, 0)
  return sum / validGrades.length
})

const gpa = computed(() => {
  const validGrades = grades.value.filter(g => g.score !== null && g.score !== undefined)
  if (validGrades.length === 0) return 0
  
  const gradePoints = validGrades.map(g => {
    if (g.score >= 90) return 4.0
    if (g.score >= 85) return 3.7
    if (g.score >= 80) return 3.3
    if (g.score >= 75) return 3.0
    if (g.score >= 70) return 2.7
    if (g.score >= 65) return 2.3
    if (g.score >= 60) return 2.0
    return 0
  })
  
  const totalPoints = gradePoints.reduce((s, p) => s + p, 0)
  return totalPoints / gradePoints.length
})

const loadGrades = async () => {
  loading.value = true
  try {
    grades.value = await request.get('/grades/my/grades')
  } catch (error) {
    ElMessage.error('加载成绩失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadGrades()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.statistics h4 {
  margin-bottom: 20px;
  color: #333;
}

.stat-item {
  background: #f5f7fa;
  padding: 20px;
  border-radius: 8px;
  text-align: center;
}

.stat-label {
  font-size: 14px;
  color: #666;
  margin-bottom: 10px;
}

.stat-value {
  font-size: 24px;
  font-weight: bold;
  color: #333;
}
</style>
