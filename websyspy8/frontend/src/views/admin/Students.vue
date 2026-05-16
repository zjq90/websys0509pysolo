<template>
  <div class="students-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学生列表</span>
          <div>
            <el-button type="primary" @click="showAddDialog = true">
              <el-icon><Plus /></el-icon>
              添加学生
            </el-button>
            <el-upload
              :action="uploadUrl"
              :headers="uploadHeaders"
              :show-file-list="false"
              accept=".xlsx,.xls"
              @success="handleUploadSuccess"
            >
              <el-button type="success">
                <el-icon><Upload /></el-icon>
                批量导入
              </el-button>
            </el-upload>
          </div>
        </div>
      </template>

      <el-form :inline="true" :model="searchForm">
        <el-form-item label="院系">
          <el-input v-model="searchForm.department" placeholder="请输入院系" />
        </el-form-item>
        <el-form-item label="专业">
          <el-input v-model="searchForm.major" placeholder="请输入专业" />
        </el-form-item>
        <el-form-item label="年级">
          <el-input v-model="searchForm.grade" placeholder="请输入年级" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadStudents">搜索</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table :data="students" style="width: 100%" v-loading="loading">
        <el-table-column prop="student_id" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="department" label="院系" width="150" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="education_type" label="培养类型" width="100" />
        <el-table-column prop="study_length" label="学制" width="80" />
        <el-table-column prop="tutor" label="导师" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === '在读' ? 'success' : 'info'">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog
      v-model="showAddDialog"
      :title="editingStudent ? '编辑学生' : '添加学生'"
      width="600px"
    >
      <el-form ref="studentForm" :model="studentForm" label-width="100px">
        <el-form-item label="学号" prop="student_id">
          <el-input v-model="studentForm.student_id" :disabled="!!editingStudent" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="studentForm.name" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-select v-model="studentForm.gender" placeholder="请选择">
            <el-option label="男" value="男" />
            <el-option label="女" value="女" />
          </el-select>
        </el-form-item>
        <el-form-item label="院系" prop="department">
          <el-input v-model="studentForm.department" />
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="studentForm.major" />
        </el-form-item>
        <el-form-item label="年级" prop="grade">
          <el-input v-model="studentForm.grade" />
        </el-form-item>
        <el-form-item label="培养类型" prop="education_type">
          <el-select v-model="studentForm.education_type" placeholder="请选择">
            <el-option label="硕士" value="硕士" />
            <el-option label="博士" value="博士" />
          </el-select>
        </el-form-item>
        <el-form-item label="学制" prop="study_length">
          <el-input-number v-model="studentForm.study_length" :min="2" :max="8" />
        </el-form-item>
        <el-form-item label="导师" prop="tutor">
          <el-input v-model="studentForm.tutor" />
        </el-form-item>
        <el-form-item label="邮箱" prop="email">
          <el-input v-model="studentForm.email" />
        </el-form-item>
        <el-form-item label="电话" prop="phone">
          <el-input v-model="studentForm.phone" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveStudent">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const students = ref([])
const loading = ref(false)
const showAddDialog = ref(false)
const editingStudent = ref(null)

const searchForm = ref({
  department: '',
  major: '',
  grade: ''
})

const studentForm = ref({
  student_id: '',
  name: '',
  gender: '',
  department: '',
  major: '',
  grade: '',
  education_type: '硕士',
  study_length: 3,
  tutor: '',
  email: '',
  phone: ''
})

const uploadUrl = import.meta.env.VITE_API_BASE_URL + '/students/import'
const uploadHeaders = {
  Authorization: 'Bearer ' + localStorage.getItem('token')
}

const loadStudents = async () => {
  loading.value = true
  try {
    const params = { ...searchForm.value }
    Object.keys(params).forEach(key => {
      if (!params[key]) delete params[key]
    })
    students.value = await request({
      url: '/students',
      method: 'get',
      params
    })
  } catch (error) {
    console.error('加载学生列表失败:', error)
  } finally {
    loading.value = false
  }
}

const resetSearch = () => {
  searchForm.value = { department: '', major: '', grade: '' }
  loadStudents()
}

const handleEdit = (row) => {
  editingStudent.value = row
  studentForm.value = { ...row }
  showAddDialog.value = true
}

const handleDelete = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要删除学生"${row.name}"吗?`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request({
      url: `/students/${row.id}`,
      method: 'delete'
    })
    ElMessage.success('删除成功')
    loadStudents()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('删除失败:', error)
    }
  }
}

const saveStudent = async () => {
  try {
    if (editingStudent.value) {
      await request({
        url: `/students/${editingStudent.value.id}`,
        method: 'put',
        data: studentForm.value
      })
      ElMessage.success('更新成功')
    } else {
      await request({
        url: '/students',
        method: 'post',
        data: studentForm.value
      })
      ElMessage.success('添加成功')
    }
    showAddDialog.value = false
    loadStudents()
  } catch (error) {
    console.error('保存失败:', error)
  }
}

const handleUploadSuccess = (response) => {
  ElMessage.success(`导入成功: ${response.imported_count} 条`)
  loadStudents()
}

onMounted(() => {
  loadStudents()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
