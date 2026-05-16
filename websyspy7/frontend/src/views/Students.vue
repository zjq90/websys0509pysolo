<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">学生管理</span>
    </div>
    
    <el-table :data="students" border style="width: 100%">
      <el-table-column prop="student_no" label="学号" width="120" />
      <el-table-column prop="user.real_name" label="姓名" width="120" />
      <el-table-column prop="discipline.name" label="学科" width="150" />
      <el-table-column prop="grade" label="年级" width="100" />
      <el-table-column prop="advisor" label="导师" width="120" />
      <el-table-column prop="degree_type" label="学位类型" width="120">
        <template #default="{ row }">
          <el-tag :type="row.degree_type === '学术型' ? 'primary' : 'success'">{{ row.degree_type }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag type="info">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
    </el-table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { studentAPI } from '@/api'

const students = ref([])

const loadStudents = async () => {
  try {
    const res = await studentAPI.getAll()
    students.value = res.data
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

onMounted(() => {
  loadStudents()
})
</script>
