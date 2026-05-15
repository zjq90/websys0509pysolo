<template>
  <div class="registration-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学期注册</span>
        </div>
      </template>
      
      <el-alert
        title="当前学期: 2024-2025学年第二学期"
        type="info"
        :closable="false"
        style="margin-bottom: 20px"
      />
      
      <el-form :model="registrationForm" label-width="120px">
        <el-form-item label="学号">
          <el-input v-model="registrationForm.studentId" disabled />
        </el-form-item>
        <el-form-item label="姓名">
          <el-input v-model="registrationForm.name" disabled />
        </el-form-item>
        <el-form-item label="学院">
          <el-input v-model="registrationForm.college" disabled />
        </el-form-item>
        <el-form-item label="专业">
          <el-input v-model="registrationForm.major" disabled />
        </el-form-item>
        <el-form-item label="注册状态">
          <el-tag :type="registrationForm.status === '已注册' ? 'success' : 'warning'">
            {{ registrationForm.status }}
          </el-tag>
        </el-form-item>
        <el-form-item>
          <el-button 
            type="primary" 
            @click="handleRegister"
            :disabled="registrationForm.status === '已注册'"
          >
            {{ registrationForm.status === '已注册' ? '已完成注册' : '提交注册申请' }}
          </el-button>
        </el-form-item>
      </el-form>
      
      <el-divider>注册历史记录</el-divider>
      
      <el-table :data="registrationHistory" border>
        <el-table-column prop="academicYear" label="学年" width="150" />
        <el-table-column prop="semester" label="学期" width="120" />
        <el-table-column prop="registerDate" label="注册日期" width="180" />
        <el-table-column prop="status" label="状态">
          <template #default="{ row }">
            <el-tag :type="row.status === '已注册' ? 'success' : 'warning'">
              {{ row.status }}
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
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const registrationForm = ref({
  studentId: '',
  name: '',
  college: '',
  major: '',
  status: '未注册'
})

const registrationHistory = ref([
  {
    academicYear: '2024-2025',
    semester: '第一学期',
    registerDate: '2024-09-01',
    status: '已注册'
  }
])

const handleRegister = () => {
  ElMessage.success('注册申请提交成功，请等待审核！')
  registrationForm.value.status = '已注册'
}

onMounted(() => {
  if (authStore.user) {
    registrationForm.value.studentId = authStore.user.username
    registrationForm.value.name = authStore.user.name
  }
})
</script>

<style scoped>
.registration-container {
  padding: 20px;
}

.card-header {
  font-size: 18px;
  font-weight: bold;
}
</style>
