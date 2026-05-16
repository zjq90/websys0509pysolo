
<template>
  <div class="student-import">
    <el-card>
      <template #header>
        <span>批量导入学生</span>
      </template>
      
      <el-alert
        title="说明"
        type="info"
        :closable="false"
        style="margin-bottom: 20px"
      >
        <ul>
          <li>请上传 DBF 格式的学生数据文件</li>
          <li>文件需包含学号、姓名字段，其他字段可选</li>
          <li>系统会自动检测并导入数据</li>
        </ul>
      </el-alert>
      
      <el-upload
        class="upload-demo"
        drag
        :action="uploadUrl"
        :headers="headers"
        :on-success="handleSuccess"
        :on-error="handleError"
        :before-upload="beforeUpload"
        name="file"
        accept=".dbf"
      >
        <el-icon class="el-icon--upload"><upload-filled /></el-icon>
        <div class="el-upload__text">
          拖拽文件到此处或 <em>点击上传</em>
        </div>
        <template #tip>
          <div class="el-upload__tip">
            仅支持 .dbf 格式文件
          </div>
        </template>
      </el-upload>
      
      <el-divider />
      
      <h4 style="margin-bottom: 15px">导入历史</h4>
      <el-table :data="importHistory" border stripe>
        <el-table-column prop="created_at" label="导入时间" width="180" />
        <el-table-column prop="file_name" label="文件名" />
        <el-table-column prop="total_count" label="总数" width="100" />
        <el-table-column prop="success_count" label="成功" width="100" />
        <el-table-column prop="fail_count" label="失败" width="100" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 'completed' ? 'success' : 'danger'">
              {{ row.status === 'completed' ? '完成' : '失败' }}
            </el-tag>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { useUserStore } from '@/store/user'
import { importStudents } from '@/api/students'

const userStore = useUserStore()

const uploadUrl = 'http://localhost:8000/api/v1/students/import/dbf'
const headers = {
  Authorization: `Bearer ${userStore.token}`
}

const importHistory = ref([])

const beforeUpload = (file) => {
  const isDBF = file.name.endsWith('.dbf')
  if (!isDBF) {
    ElMessage.error('只能上传 DBF 格式文件!')
    return false
  }
  return true
}

const handleSuccess = (response, file) => {
  if (response.code === 200) {
    ElMessage.success('导入成功!')
    importHistory.value.unshift({
      created_at: new Date().toLocaleString(),
      file_name: file.name,
      total_count: response.data?.total_count || 0,
      success_count: response.data?.success_count || 0,
      fail_count: response.data?.fail_count || 0,
      status: 'completed'
    })
  } else {
    ElMessage.error(response.message || '导入失败')
  }
}

const handleError = (error) => {
  console.error('上传失败:', error)
  ElMessage.error('上传失败，请检查网络连接')
}
</script>

<style scoped lang="scss">
.upload-demo {
  width: 100%;
}
</style>
