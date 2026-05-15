<template>
  <div class="enrollment-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>新生入学管理</span>
          <el-button type="primary" @click="showAddDialog = true">
            新增新生
          </el-button>
        </div>
      </template>
      
      <el-row :gutter="20" style="margin-bottom: 20px">
        <el-col :span="6">
          <el-input v-model="searchForm.keyword" placeholder="搜索学号/姓名" clearable>
            <template #append>
              <el-button icon="Search" @click="handleSearch" />
            </template>
          </el-input>
        </el-col>
        <el-col :span="6">
          <el-select v-model="searchForm.college" placeholder="选择学院" clearable style="width: 100%">
            <el-option label="计算机学院" value="计算机学院" />
            <el-option label="信息工程学院" value="信息工程学院" />
          </el-select>
        </el-col>
        <el-col :span="6">
          <el-select v-model="searchForm.reportStatus" placeholder="报到状态" clearable style="width: 100%">
            <el-option label="未报到" value="未报到" />
            <el-option label="已报到" value="已报到" />
          </el-select>
        </el-col>
        <el-col :span="6">
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-col>
      </el-row>
      
      <el-table :data="enrollmentList" border stripe>
        <el-table-column prop="studentId" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="college" label="学院" width="150" />
        <el-table-column prop="major" label="专业" width="150" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="faceVerified" label="人脸比对" width="100">
          <template #default="{ row }">
            <el-tag :type="row.faceVerified ? 'success' : 'info'">
              {{ row.faceVerified ? '已通过' : '未比对' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="infoVerified" label="信息核对" width="100">
          <template #default="{ row }">
            <el-tag :type="row.infoVerified ? 'success' : 'warning'">
              {{ row.infoVerified ? '已核对' : '待核对' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="reportStatus" label="报到状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.reportStatus === '已报到' ? 'success' : 'warning'">
              {{ row.reportStatus }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleVerify(row)">信息核对</el-button>
            <el-button size="small" type="primary" @click="handleReport(row)">
              确认报到
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.currentPage"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end"
      />
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="新增新生信息" width="600px">
      <el-form :model="newStudentForm" label-width="100px">
        <el-form-item label="学号" required>
          <el-input v-model="newStudentForm.studentId" placeholder="自动生成或手动输入" />
        </el-form-item>
        <el-form-item label="姓名" required>
          <el-input v-model="newStudentForm.name" />
        </el-form-item>
        <el-form-item label="性别">
          <el-radio-group v-model="newStudentForm.gender">
            <el-radio label="男">男</el-radio>
            <el-radio label="女">女</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="学院" required>
          <el-select v-model="newStudentForm.college" style="width: 100%">
            <el-option label="计算机学院" value="计算机学院" />
            <el-option label="信息工程学院" value="信息工程学院" />
          </el-select>
        </el-form-item>
        <el-form-item label="专业" required>
          <el-input v-model="newStudentForm.major" />
        </el-form-item>
        <el-form-item label="年级">
          <el-input v-model="newStudentForm.grade" />
        </el-form-item>
        <el-form-item label="身份证号">
          <el-input v-model="newStudentForm.idCard" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="handleAddStudent">确认添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'

const showAddDialog = ref(false)

const searchForm = reactive({
  keyword: '',
  college: '',
  reportStatus: ''
})

const pagination = reactive({
  currentPage: 1,
  pageSize: 10,
  total: 3
})

const newStudentForm = reactive({
  studentId: '',
  name: '',
  gender: '男',
  college: '',
  major: '',
  grade: '2024',
  idCard: ''
})

const enrollmentList = ref([
  {
    studentId: '2024001',
    name: '张三',
    gender: '男',
    college: '计算机学院',
    major: '计算机科学与技术',
    grade: '2024',
    faceVerified: true,
    infoVerified: true,
    reportStatus: '已报到'
  },
  {
    studentId: '2024002',
    name: '李四',
    gender: '女',
    college: '计算机学院',
    major: '软件工程',
    grade: '2024',
    faceVerified: true,
    infoVerified: true,
    reportStatus: '已报到'
  },
  {
    studentId: '2023001',
    name: '王五',
    gender: '男',
    college: '信息工程学院',
    major: '人工智能',
    grade: '2023',
    faceVerified: true,
    infoVerified: true,
    reportStatus: '已报到'
  }
])

const handleSearch = () => {
  ElMessage.info('查询功能已触发')
}

const handleReset = () => {
  searchForm.keyword = ''
  searchForm.college = ''
  searchForm.reportStatus = ''
  ElMessage.info('已重置查询条件')
}

const handleVerify = (row) => {
  row.infoVerified = true
  ElMessage.success(`${row.name} 的信息已核对完成`)
}

const handleReport = (row) => {
  row.reportStatus = '已报到'
  row.faceVerified = true
  ElMessage.success(`${row.name} 报到确认成功，已完成人脸比对`)
}

const handleAddStudent = () => {
  if (!newStudentForm.studentId || !newStudentForm.name || !newStudentForm.college || !newStudentForm.major) {
    ElMessage.warning('请填写必填项')
    return
  }
  enrollmentList.value.unshift({
    ...newStudentForm,
    faceVerified: false,
    infoVerified: false,
    reportStatus: '未报到'
  })
  pagination.total++
  showAddDialog.value = false
  ElMessage.success('新生信息添加成功')
}
</script>

<style scoped>
.enrollment-container {
  padding: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 18px;
  font-weight: bold;
}
</style>
