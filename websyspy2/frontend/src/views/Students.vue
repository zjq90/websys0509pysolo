<template>
  <div class="students">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学生列表</span>
          <div>
            <el-button type="primary" @click="handleAdd">新增学生</el-button>
            <el-button type="success" @click="exportData">导出数据</el-button>
          </div>
        </div>
      </template>

      <el-form :inline="true" :model="queryForm" class="search-form">
        <el-form-item label="学号">
          <el-input v-model="queryForm.student_id" placeholder="请输入学号" clearable />
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="queryForm.name" placeholder="请输入姓名" clearable />
        </el-form-item>
        <el-form-item label="学院">
          <el-input v-model="queryForm.college" placeholder="请输入学院" clearable />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="queryForm.status" placeholder="请选择状态" clearable>
            <el-option label="在读" value="在读" />
            <el-option label="休学" value="休学" />
            <el-option label="退学" value="退学" />
            <el-option label="毕业" value="毕业" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadStudents">查询</el-button>
          <el-button @click="resetQuery">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table :data="students" border stripe style="width: 100%; margin-top: 20px;">
        <el-table-column prop="student_id" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="college" label="学院" width="150" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="student_type" label="类型" width="80" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="is_registered" label="注册状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_registered ? 'success' : 'warning'">
              {{ row.is_registered ? '已注册' : '未注册' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="is_paid" label="缴费状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_paid ? 'success' : 'danger'">
              {{ row.is_paid ? '已缴费' : '未缴费' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-pagination
        v-model:current-page="queryForm.page"
        v-model:page-size="queryForm.page_size"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end;"
        @size-change="loadStudents"
        @current-change="loadStudents"
      />
    </el-card>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑学生' : '新增学生'" width="600px">
      <el-form :model="studentForm" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="学号" prop="student_id">
          <el-input v-model="studentForm.student_id" :disabled="isEdit" />
        </el-form-item>
        <el-form-item label="姓名" prop="name">
          <el-input v-model="studentForm.name" />
        </el-form-item>
        <el-form-item label="性别" prop="gender">
          <el-select v-model="studentForm.gender">
            <el-option label="男" value="男" />
            <el-option label="女" value="女" />
          </el-select>
        </el-form-item>
        <el-form-item label="年级" prop="grade">
          <el-input v-model="studentForm.grade" />
        </el-form-item>
        <el-form-item label="学院" prop="college">
          <el-input v-model="studentForm.college" />
        </el-form-item>
        <el-form-item label="专业" prop="major">
          <el-input v-model="studentForm.major" />
        </el-form-item>
        <el-form-item label="学生类型" prop="student_type">
          <el-select v-model="studentForm.student_type">
            <el-option label="硕士" value="硕士" />
            <el-option label="博士" value="博士" />
          </el-select>
        </el-form-item>
        <el-form-item label="导师" prop="tutor">
          <el-input v-model="studentForm.tutor" />
        </el-form-item>
        <el-form-item label="班级" prop="class_name">
          <el-input v-model="studentForm.class_name" />
        </el-form-item>
        <el-form-item label="状态" prop="status">
          <el-select v-model="studentForm.status">
            <el-option label="在读" value="在读" />
            <el-option label="休学" value="休学" />
            <el-option label="退学" value="退学" />
            <el-option label="毕业" value="毕业" />
          </el-select>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="saving">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

const students = ref([])
const total = ref(0)
const dialogVisible = ref(false)
const isEdit = ref(false)
const saving = ref(false)
const formRef = ref()

const queryForm = reactive({
  student_id: '',
  name: '',
  college: '',
  status: '',
  page: 1,
  page_size: 20
})

const studentForm = reactive({
  id: null,
  student_id: '',
  name: '',
  gender: '',
  grade: '',
  college: '',
  major: '',
  student_type: '',
  tutor: '',
  class_name: '',
  status: '在读'
})

const rules = {
  student_id: [{ required: true, message: '请输入学号', trigger: 'blur' }],
  name: [{ required: true, message: '请输入姓名', trigger: 'blur' }]
}

const getStatusType = (status) => {
  const types = {
    '在读': 'success',
    '休学': 'warning',
    '退学': 'danger',
    '毕业': 'info'
  }
  return types[status] || 'info'
}

const loadStudents = async () => {
  try {
    const params = { ...queryForm }
    Object.keys(params).forEach(key => {
      if (!params[key]) delete params[key]
    })
    
    const response = await api.get('/students', { params })
    students.value = response.data.data
    total.value = response.data.total
  } catch (error) {
    ElMessage.error('加载学生列表失败')
  }
}

const resetQuery = () => {
  Object.assign(queryForm, {
    student_id: '',
    name: '',
    college: '',
    status: '',
    page: 1,
    page_size: 20
  })
  loadStudents()
}

const handleAdd = () => {
  isEdit.value = false
  Object.keys(studentForm).forEach(key => {
    studentForm[key] = key === 'status' ? '在读' : key === 'id' ? null : ''
  })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  Object.assign(studentForm, row)
  dialogVisible.value = true
}

const handleSave = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      saving.value = true
      try {
        if (isEdit.value) {
          await api.put(`/students/${studentForm.student_id}`, studentForm)
          ElMessage.success('更新成功')
        } else {
          await api.post('/students', studentForm)
          ElMessage.success('添加成功')
        }
        dialogVisible.value = false
        loadStudents()
      } catch (error) {
        ElMessage.error('保存失败')
      } finally {
        saving.value = false
      }
    }
  })
}

const handleDelete = (row) => {
  ElMessageBox.confirm('确定要删除该学生吗？', '提示', {
    confirmButtonText: '确定',
    cancelButtonText: '取消',
    type: 'warning'
  }).then(async () => {
    try {
      await api.delete(`/students/${row.student_id}`)
      ElMessage.success('删除成功')
      loadStudents()
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

const exportData = () => {
  ElMessage.info('导出功能开发中...')
}

loadStudents()
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  background: #f5f7fa;
  padding: 20px;
  border-radius: 5px;
}
</style>
