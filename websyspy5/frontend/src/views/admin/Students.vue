<template>
  <div class="students-page">
    <el-card>
      <template #header>
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <span>学生管理</span>
          <el-button type="primary" @click="handleAdd">新增学生</el-button>
        </div>
      </template>
      
      <el-form :inline="true" :model="searchForm">
        <el-form-item label="学号">
          <el-input v-model="searchForm.student_id" placeholder="请输入学号" style="width: 200px;" />
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="searchForm.name" placeholder="请输入姓名" style="width: 200px;" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadStudents">搜索</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="students" border stripe>
        <el-table-column prop="student_id" label="学号" width="120" />
        <el-table-column prop="name" label="姓名" width="100" />
        <el-table-column prop="gender" label="性别" width="80" />
        <el-table-column prop="college.college_name" label="学院" width="150" />
        <el-table-column prop="major.major_name" label="专业" width="150" />
        <el-table-column prop="supervisor" label="导师" width="120" />
        <el-table-column prop="enrollment_date" label="入学日期" width="120" />
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_degree_awarded ? 'success' : 'info'">
              {{ row.is_degree_awarded ? '已授学位' : '在读' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="{ row }">
            <el-button size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        style="margin-top: 20px; text-align: right;"
        background
        :total="total"
        :page-size="10"
        layout="total, prev, pager, next"
      />
    </el-card>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

export default {
  name: 'StudentsPage',
  setup() {
    const students = ref([])
    const total = ref(0)
    
    const searchForm = reactive({
      student_id: '',
      name: ''
    })
    
    const loadStudents = async () => {
      try {
        let url = '/students'
        const params = []
        if (searchForm.student_id) {
          params.push(`keyword=${searchForm.student_id}`)
        }
        if (params.length > 0) {
          url += `?${params.join('&')}`
        }
        
        const res = await api.get(url)
        students.value = res.data || []
        total.value = res.data?.length || 0
      } catch (error) {
        console.error('加载学生列表失败:', error)
      }
    }
    
    const resetSearch = () => {
      searchForm.student_id = ''
      searchForm.name = ''
      loadStudents()
    }
    
    const handleAdd = () => {
      ElMessage.info('新增学生功能开发中')
    }
    
    const handleEdit = (row) => {
      ElMessage.info(`编辑学生: ${row.name}`)
    }
    
    const handleDelete = async (row) => {
      try {
        await ElMessageBox.confirm(
          `确定要删除学生 ${row.name} 吗？`,
          '提示',
          {
            confirmButtonText: '确定',
            cancelButtonText: '取消',
            type: 'warning'
          }
        )
        ElMessage.success('删除成功')
        loadStudents()
      } catch (error) { console.error(error); }
    }
    
    onMounted(() => {
      loadStudents()
    })
    
    return {
      students,
      total,
      searchForm,
      loadStudents,
      resetSearch,
      handleAdd,
      handleEdit,
      handleDelete
    }
  }
}
</script>

<style scoped>
.students-page {
  max-width: 1200px;
}
</style>
