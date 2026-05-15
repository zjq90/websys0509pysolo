<template>
  <div class="personal-plan-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>个人培养计划</span>
          <el-button type="primary" @click="showAddCourseDialog = true" v-if="plan.status === 'draft'">
            <el-icon><Plus /></el-icon> 添加课程
          </el-button>
          <el-button type="success" @click="submitPlan" v-if="plan.status === 'draft'">
            <el-icon><Check /></el-icon> 提交审核
          </el-button>
        </div>
      </template>
      
      <div v-if="plan" class="plan-info">
        <el-descriptions title="计划信息" :column="2" border>
          <el-descriptions-item label="学生">{{ plan.student?.user?.real_name }}</el-descriptions-item>
          <el-descriptions-item label="学号">{{ plan.student?.student_no }}</el-descriptions-item>
          <el-descriptions-item label="培养方案">{{ plan.training_program?.name }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag :type="getStatusType(plan.status)">
              {{ getStatusText(plan.status) }}
            </el-tag>
          </el-descriptions-item>
          <el-descriptions-item label="导师意见" v-if="plan.supervisor_comment" :span="2">
            {{ plan.supervisor_comment }}
          </el-descriptions-item>
        </el-descriptions>
        
        <el-divider />
        
        <h4>已选课程</h4>
        <el-table :data="courses" style="width: 100%" v-loading="loading">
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
          <el-table-column prop="semester" label="修读学期" width="120" />
          <el-table-column prop="is_elective" label="课程属性" width="100">
            <template #default="{ row }">
              <el-tag :type="row.is_elective ? 'success' : 'danger'">
                {{ row.is_elective ? '选修' : '必修' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作" width="100" v-if="plan.status === 'draft'">
            <template #default="{ row }">
              <el-button size="small" type="danger" @click="removeCourse(row)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-card>
    
    <el-dialog v-model="showAddCourseDialog" title="添加课程" width="600px">
      <el-form :model="courseForm" label-width="100px">
        <el-form-item label="课程" prop="course_id">
          <el-select v-model="courseForm.course_id" style="width: 100%" filterable>
            <el-option v-for="course in allCourses" :key="course.id" :label="course.name" :value="course.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="修读学期" prop="semester">
          <el-select v-model="courseForm.semester" style="width: 100%">
            <el-option label="第一学期" value="第一学期" />
            <el-option label="第二学期" value="第二学期" />
            <el-option label="第三学期" value="第三学期" />
            <el-option label="第四学期" value="第四学期" />
          </el-select>
        </el-form-item>
        <el-form-item label="是否选修">
          <el-switch v-model="courseForm.is_elective" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddCourseDialog = false">取消</el-button>
        <el-button type="primary" @click="addCourse">添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '@/stores/user'
import request from '@/utils/request'

const userStore = useUserStore()
const user = computed(() => userStore.user)

const loading = ref(false)
const plan = ref({})
const courses = ref([])
const allCourses = ref([])
const showAddCourseDialog = ref(false)

const courseForm = reactive({
  course_id: null,
  semester: '第一学期',
  is_elective: false
})

const getStatusType = (status) => {
  const typeMap = {
    draft: 'info',
    submitted: 'warning',
    approved: 'success',
    rejected: 'danger'
  }
  return typeMap[status] || 'info'
}

const getStatusText = (status) => {
  const textMap = {
    draft: '草稿',
    submitted: '已提交',
    approved: '已通过',
    rejected: '已驳回'
  }
  return textMap[status] || status
}

const loadPlan = async () => {
  loading.value = true
  try {
    const plans = await request.get('/personal-plans')
    if (plans.length > 0) {
      plan.value = plans[0]
      loadCourses(plan.value.id)
    }
  } catch (error) {
    ElMessage.error('加载个人培养计划失败')
  } finally {
    loading.value = false
  }
}

const loadCourses = async (planId) => {
  try {
    courses.value = await request.get(`/personal-plans/${planId}/courses`)
  } catch (error) {
    console.error('加载课程失败:', error)
  }
}

const loadAllCourses = async () => {
  try {
    allCourses.value = await request.get('/courses')
  } catch (error) {
    console.error('加载课程列表失败:', error)
  }
}

const addCourse = async () => {
  try {
    await request.post(`/personal-plans/${plan.value.id}/courses`, courseForm)
    ElMessage.success('添加成功')
    showAddCourseDialog.value = false
    loadCourses(plan.value.id)
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const removeCourse = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该课程吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    ElMessage.success('删除成功')
    loadCourses(plan.value.id)
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const submitPlan = async () => {
  try {
    await ElMessageBox.confirm('确定提交个人培养计划吗？提交后将无法修改。', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request.post(`/personal-plans/${plan.value.id}/submit`)
    ElMessage.success('提交成功')
    loadPlan()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('提交失败')
    }
  }
}

onMounted(() => {
  loadPlan()
  loadAllCourses()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.plan-info {
  padding: 20px;
}

.plan-info h4 {
  margin: 20px 0 10px 0;
  color: #333;
}
</style>
