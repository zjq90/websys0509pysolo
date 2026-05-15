<template>
  <div class="courses-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>课程列表</span>
          <el-button type="primary" @click="showAddDialog = true" v-if="['admin', 'department_admin'].includes(user.role)">
            <el-icon><Plus /></el-icon> 添加课程
          </el-button>
        </div>
      </template>
      
      <el-row :gutter="20" style="margin-bottom: 20px">
        <el-col :span="6">
          <el-select v-model="filters.course_type" placeholder="课程类型" clearable style="width: 100%" @change="loadCourses">
            <el-option label="必修课" value="required" />
            <el-option label="选修课" value="elective" />
            <el-option label="公共课" value="public" />
          </el-select>
        </el-col>
      </el-row>
      
      <el-table :data="courses" style="width: 100%" v-loading="loading">
        <el-table-column prop="code" label="课程代码" width="120" />
        <el-table-column prop="name" label="课程名称" width="200" />
        <el-table-column prop="credits" label="学分" width="80" />
        <el-table-column prop="hours" label="学时" width="80" />
        <el-table-column prop="course_type" label="课程类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.course_type === 'required' ? 'danger' : 'success'">
              {{ row.course_type === 'required' ? '必修课' : '选修课' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="150" v-if="['admin', 'department_admin'].includes(user.role)">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="editCourse(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteCourse(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加课程" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="课程代码" prop="code">
          <el-input v-model="formData.code" />
        </el-form-item>
        <el-form-item label="课程名称" prop="name">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-form-item label="学分" prop="credits">
          <el-input-number v-model="formData.credits" :min="0.5" :max="10" :step="0.5" style="width: 100%" />
        </el-form-item>
        <el-form-item label="学时" prop="hours">
          <el-input-number v-model="formData.hours" :min="1" :max="200" style="width: 100%" />
        </el-form-item>
        <el-form-item label="课程类型" prop="course_type">
          <el-select v-model="formData.course_type" style="width: 100%">
            <el-option label="必修课" value="required" />
            <el-option label="选修课" value="elective" />
            <el-option label="公共课" value="public" />
          </el-select>
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="formData.description" type="textarea" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveCourse">保存</el-button>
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
const courses = ref([])
const showAddDialog = ref(false)

const filters = reactive({
  course_type: ''
})

const formData = reactive({
  code: '',
  name: '',
  credits: 3,
  hours: 48,
  course_type: 'required',
  description: ''
})

const loadCourses = async () => {
  loading.value = true
  try {
    let url = '/courses'
    if (filters.course_type) {
      url += `?course_type=${filters.course_type}`
    }
    courses.value = await request.get(url)
  } catch (error) {
    ElMessage.error('加载课程列表失败')
  } finally {
    loading.value = false
  }
}

const saveCourse = async () => {
  try {
    await request.post('/courses', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadCourses()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const editCourse = (row) => {
  ElMessage.info('编辑功能开发中...')
}

const deleteCourse = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该课程吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request.delete(`/courses/${row.id}`)
    ElMessage.success('删除成功')
    loadCourses()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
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
