<template>
  <div class="students-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学生列表</span>
          <el-button type="primary" @click="showAddDialog = true" v-if="['admin', 'department_admin'].includes(user.role)">
            <el-icon><Plus /></el-icon> 添加学生
          </el-button>
        </div>
      </template>
      
      <el-table :data="students" style="width: 100%" v-loading="loading">
        <el-table-column prop="student_no" label="学号" width="120" />
        <el-table-column prop="user.real_name" label="姓名" width="100">
          <template #default="{ row }">
            {{ row.user?.real_name }}
          </template>
        </el-table-column>
        <el-table-column prop="department.name" label="院系" width="150">
          <template #default="{ row }">
            {{ row.department?.name }}
          </template>
        </el-table-column>
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="is_joint_training" label="联合培养" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_joint_training ? 'success' : 'info'">
              {{ row.is_joint_training ? '是' : '否' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" @click="viewDetail(row)">查看</el-button>
            <el-button size="small" type="primary" @click="editStudent(row)" v-if="['admin', 'department_admin'].includes(user.role)">编辑</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加学生" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="学号" prop="student_no">
          <el-input v-model="formData.student_no" />
        </el-form-item>
        <el-form-item label="年级" prop="grade">
          <el-input v-model="formData.grade" />
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="formData.major" />
        </el-form-item>
        <el-form-item label="院系" prop="department_id">
          <el-select v-model="formData.department_id" style="width: 100%">
            <el-option v-for="dept in departments" :key="dept.id" :label="dept.name" :value="dept.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="联合培养">
          <el-switch v-model="formData.is_joint_training" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveStudent">保存</el-button>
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
const students = ref([])
const departments = ref([])
const showAddDialog = ref(false)

const formData = reactive({
  student_no: '',
  grade: '',
  major: '',
  department_id: null,
  is_joint_training: false
})

const loadStudents = async () => {
  loading.value = true
  try {
    students.value = await request.get('/students')
  } catch (error) {
    ElMessage.error('加载学生列表失败')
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

const saveStudent = async () => {
  try {
    await request.post('/students', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadStudents()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const viewDetail = (row) => {
  ElMessage.info('查看详情功能开发中...')
}

const editStudent = (row) => {
  ElMessage.info('编辑功能开发中...')
}

onMounted(() => {
  loadStudents()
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
