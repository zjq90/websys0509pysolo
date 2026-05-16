
<template>
  <div class="student-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学生列表</span>
          <div class="header-actions">
            <el-button type="primary" @click="handleAdd">
              <el-icon><Plus /></el-icon>
              新增学生
            </el-button>
          </div>
        </div>
      </template>
      
      <el-form :inline="true" :model="searchForm" class="search-form">
        <el-form-item label="关键词">
          <el-input v-model="searchForm.keyword" placeholder="姓名/学号" clearable style="width: 200px" />
        </el-form-item>
        <el-form-item label="学生类型">
          <el-select v-model="searchForm.student_type" placeholder="全部" clearable style="width: 150px">
            <el-option label="硕士" value="硕士" />
            <el-option label="博士" value="博士" />
            <el-option label="同等学力" value="同等学力" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadStudents">查询</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="tableData" border stripe style="width: 100%" v-loading="loading">
        <el-table-column prop="student_id" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="student_type" label="学生类型" width="100" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="degree" label="学位" width="100" />
        <el-table-column prop="status" label="状态" width="100" />
        <el-table-column prop="tutor" label="导师" width="100" />
        <el-table-column prop="phone" label="联系电话" width="130" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="searchForm.page"
        v-model:page-size="searchForm.page_size"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="loadStudents"
        @current-change="loadStudents"
        style="margin-top: 20px; justify-content: flex-end"
      />
    </el-card>
    
    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑学生' : '新增学生'" width="700px">
      <el-form :model="studentForm" label-width="100px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="学号" prop="student_id">
              <el-input v-model="studentForm.student_id" :disabled="isEdit" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="姓名" prop="name">
              <el-input v-model="studentForm.name" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="性别">
              <el-select v-model="studentForm.gender" style="width: 100%">
                <el-option label="男" value="男" />
                <el-option label="女" value="女" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学生类型">
              <el-select v-model="studentForm.student_type" style="width: 100%">
                <el-option label="硕士" value="硕士" />
                <el-option label="博士" value="博士" />
                <el-option label="同等学力" value="同等学力" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="专业">
              <el-input v-model="studentForm.major" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学位">
              <el-input v-model="studentForm.degree" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="状态">
              <el-select v-model="studentForm.status" style="width: 100%">
                <el-option label="在读" value="在读" />
                <el-option label="休学" value="休学" />
                <el-option label="毕业" value="毕业" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="导师">
              <el-input v-model="studentForm.tutor" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="联系电话">
              <el-input v-model="studentForm.phone" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="邮箱">
              <el-input v-model="studentForm.email" />
            </el-form-item>
          </el-col>
          <el-col :span="24">
            <el-form-item label="地址">
              <el-input v-model="studentForm.address" type="textarea" :rows="2" />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave" :loading="submitLoading">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getStudents, createStudent, updateStudent, deleteStudent } from '@/api/students'

const loading = ref(false)
const submitLoading = ref(false)
const dialogVisible = ref(false)
const isEdit = ref(false)
const total = ref(0)
const tableData = ref([])

const searchForm = reactive({
  keyword: '',
  student_type: '',
  page: 1,
  page_size: 20
})

const studentForm = reactive({
  student_id: '',
  name: '',
  gender: '',
  student_type: '',
  major: '',
  degree: '',
  status: '在读',
  tutor: '',
  phone: '',
  email: '',
  address: ''
})

const loadStudents = async () => {
  loading.value = true
  try {
    const res = await getStudents(searchForm)
    tableData.value = res.data.data
    total.value = res.data.total
  } catch (error) {
    console.error('加载学生列表失败:', error)
  } finally {
    loading.value = false
  }
}

const resetSearch = () => {
  searchForm.keyword = ''
  searchForm.student_type = ''
  searchForm.page = 1
  loadStudents()
}

const handleAdd = () => {
  isEdit.value = false
  Object.keys(studentForm).forEach(key => {
    studentForm[key] = key === 'status' ? '在读' : ''
  })
  dialogVisible.value = true
}

const handleEdit = (row) => {
  isEdit.value = true
  Object.assign(studentForm, row)
  dialogVisible.value = true
}

const handleSave = async () => {
  if (!studentForm.student_id || !studentForm.name) {
    ElMessage.warning('请填写必填项')
    return
  }
  
  submitLoading.value = true
  try {
    if (isEdit.value) {
      await updateStudent(studentForm.id, studentForm)
      ElMessage.success('更新成功')
    } else {
      await createStudent(studentForm)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadStudents()
  } catch (error) {
    console.error('保存失败:', error)
  } finally {
    submitLoading.value = false
  }
}

const handleDelete = (row) => {
  ElMessageBox.confirm(`确定要删除学生 ${row.name} 吗?`, '提示', {
    type: 'warning'
  }).then(async () => {
    try {
      await deleteStudent(row.id)
      ElMessage.success('删除成功')
      loadStudents()
    } catch (error) {
      console.error('删除失败:', error)
    }
  }).catch(() => {})
}

onMounted(() => {
  loadStudents()
})
</script>

<style scoped lang="scss">
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.search-form {
  margin-bottom: 20px;
}
</style>
