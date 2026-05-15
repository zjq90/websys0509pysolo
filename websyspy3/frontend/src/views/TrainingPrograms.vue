<template>
  <div class="training-programs-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>培养方案</span>
          <el-button type="primary" @click="showAddDialog = true" v-if="['admin', 'department_admin'].includes(user.role)">
            <el-icon><Plus /></el-icon> 添加方案
          </el-button>
        </div>
      </template>
      
      <el-table :data="programs" style="width: 100%" v-loading="loading">
        <el-table-column prop="name" label="方案名称" width="200" />
        <el-table-column prop="department.name" label="所属院系" width="150">
          <template #default="{ row }">
            {{ row.department?.name }}
          </template>
        </el-table-column>
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="total_credits_required" label="总学分要求" width="120" />
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'info'">
              {{ row.is_active ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" @click="viewCourses(row)">查看课程</el-button>
            <el-button size="small" type="primary" @click="editProgram(row)" v-if="['admin', 'department_admin'].includes(user.role)">编辑</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加培养方案" width="600px">
      <el-form :model="formData" label-width="120px">
        <el-form-item label="方案名称" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-form-item label="所属院系" prop="department_id">
          <el-select v-model="formData.department_id" style="width: 100%">
            <el-option v-for="dept in departments" :key="dept.id" :label="dept.name" :value="dept.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="formData.major" />
        </el-form-item>
        <el-form-item label="年级" prop="grade">
          <el-input v-model="formData.grade" />
        </el-form-item>
        <el-form-item label="总学分要求" prop="total_credits_required">
          <el-input-number v-model="formData.total_credits_required" :min="1" :max="200" style="width: 100%" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="formData.description" type="textarea" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveProgram">保存</el-button>
      </template>
    </el-dialog>
    
    <el-dialog v-model="showCoursesDialog" title="方案课程" width="800px">
      <el-table :data="programCourses" style="width: 100%">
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
        <el-table-column prop="course_type" label="课程类型" width="100" />
        <el-table-column prop="is_required" label="是否必修" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_required ? 'danger' : 'success'">
              {{ row.is_required ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
      </el-table>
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
const programs = ref([])
const departments = ref([])
const programCourses = ref([])
const showAddDialog = ref(false)
const showCoursesDialog = ref(false)

const formData = reactive({
  name: '',
  department_id: null,
  major: '',
  grade: '',
  total_credits_required: 32,
  description: ''
})

const loadPrograms = async () => {
  loading.value = true
  try {
    programs.value = await request.get('/training-programs')
  } catch (error) {
    ElMessage.error('加载培养方案失败')
  } finally {
    loading.value = false
  }
}

const loadDepartments = async () => {
  try {
    departments.value = await request.get('/departments')
  } catch (error) {
    console.error('加载院系列表失败:', error)
  }
}

const saveProgram = async () => {
  try {
    await request.post('/training-programs', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadPrograms()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const viewCourses = async (row) => {
  try {
    programCourses.value = await request.get(`/training-programs/${row.id}/courses`)
    showCoursesDialog.value = true
  } catch (error) {
    ElMessage.error('加载课程失败')
  }
}

const editProgram = (row) => {
  ElMessage.info('编辑功能开发中...')
}

onMounted(() => {
  loadPrograms()
  loadDepartments()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
