<template>
  <div class="grades-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>成绩列表</span>
          <el-button type="primary" @click="showAddDialog = true" v-if="['admin', 'department_admin', 'teacher'].includes(user.role)">
            <el-icon><Plus /></el-icon> 添加成绩
          </el-button>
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
        <el-table-column prop="student.student_no" label="学号" width="100">
          <template #default="{ row }">
            {{ row.student?.student_no }}
          </template>
        </el-table-column>
        <el-table-column prop="student.user.real_name" label="姓名" width="100">
          <template #default="{ row }">
            {{ row.student?.user?.real_name }}
          </template>
        </el-table-column>
        <el-table-column prop="course.name" label="课程名称" width="150">
          <template #default="{ row }">
            {{ row.course?.name }}
          </template>
        </el-table-column>
        <el-table-column prop="course.credits" label="学分" width="80">
          <template #default="{ row }">
            {{ row.course?.credits }}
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
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="is_from_joint_unit" label="来源" width="100">
          <template #default="{ row }">
            {{ row.is_from_joint_unit ? '联合培养' : '本校' }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" v-if="['admin', 'department_admin', 'teacher'].includes(user.role)">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="editGrade(row)" v-if="row.status !== 'published'">编辑</el-button>
            <el-button size="small" @click="confirmGrade(row)" v-if="row.status === 'pending'">确认</el-button>
            <el-button size="small" type="success" @click="publishGrade(row)" v-if="row.status === 'confirmed'">发布</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加成绩" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="学生" prop="student_id">
          <el-select v-model="formData.student_id" style="width: 100%" filterable>
            <el-option v-for="student in students" :key="student.id" :label="student.user.real_name" :value="student.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="课程" prop="course_id">
          <el-select v-model="formData.course_id" style="width: 100%" filterable>
            <el-option v-for="course in courses" :key="course.id" :label="course.name" :value="course.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="学期" prop="semester">
          <el-select v-model="formData.semester" style="width: 100%">
            <el-option label="2024春季" value="2024春季" />
            <el-option label="2024秋季" value="2024秋季" />
            <el-option label="2025春季" value="2025春季" />
          </el-select>
        </el-form-item>
        <el-form-item label="分数" prop="score">
          <el-input-number v-model="formData.score" :min="0" :max="100" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveGrade">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const userStore = useUserStore()
const user = computed(() => userStore.user)

const loading = ref(false)
const grades = ref([])
const students = ref([])
const courses = ref([])
const showAddDialog = ref(false)

const filters = reactive({
  semester: ''
})

const formData = reactive({
  student_id: null,
  course_id: null,
  semester: '',
  score: null
})

const getScoreType = (score) => {
  if (score >= 90) return 'success'
  if (score >= 60) return 'warning'
  return 'danger'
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

const loadGrades = async () => {
  loading.value = true
  try {
    let url = '/grades'
    if (filters.semester) {
      url += `?semester=${filters.semester}`
    }
    grades.value = await request.get(url)
  } catch (error) {
    ElMessage.error('加载成绩列表失败')
  } finally {
    loading.value = false
  }
}

const loadStudents = async () => {
  try {
    students.value = await request.get('/students')
  } catch (error) {
    console.error('加载学生列表失败:', error)
  }
}

const loadCourses = async () => {
  try {
    courses.value = await request.get('/courses')
  } catch (error) {
    console.error('加载课程列表失败:', error)
  }
}

const saveGrade = async () => {
  try {
    await request.post('/grades', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadGrades()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const editGrade = (row) => {
  ElMessage.info('编辑成绩功能开发中...')
}

const confirmGrade = async (row) => {
  try {
    await request.post(`/grades/${row.id}/confirm`)
    ElMessage.success('确认成功')
    loadGrades()
  } catch (error) {
    ElMessage.error('确认失败')
  }
}

const publishGrade = async (row) => {
  try {
    await request.post(`/grades/${row.id}/publish`)
    ElMessage.success('发布成功')
    loadGrades()
  } catch (error) {
    ElMessage.error('发布失败')
  }
}

onMounted(() => {
  loadGrades()
  loadStudents()
  loadCourses()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
