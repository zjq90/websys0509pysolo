<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">个人中心</div>
    </div>
    
    <el-row :gutter="20">
      <el-col :span="8">
        <div class="card profile-card">
          <div class="avatar-section">
            <el-avatar :size="100">
              {{ userStore.userInfo?.full_name?.charAt(0) }}
            </el-avatar>
            <h2 class="user-name">{{ userStore.userInfo?.full_name }}</h2>
            <p class="user-role">
              <el-tag :type="userStore.userInfo?.role === 'admin' ? 'danger' : 'primary'">
                {{ userStore.userInfo?.role === 'admin' ? '管理员' : '博士后' }}
              </el-tag>
            </p>
          </div>
          
          <el-descriptions :column="1" border>
            <el-descriptions-item label="用户名">
              {{ userStore.userInfo?.username }}
            </el-descriptions-item>
            <el-descriptions-item label="邮箱">
              {{ userStore.userInfo?.email || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="科室">
              {{ userStore.userInfo?.department || '-' }}
            </el-descriptions-item>
            <el-descriptions-item v-if="userStore.isPostdoc" label="博士后编号">
              {{ userStore.userInfo?.postdoc_number || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="联系电话">
              {{ userStore.userInfo?.phone || '-' }}
            </el-descriptions-item>
            <el-descriptions-item label="注册时间">
              {{ formatDate(userStore.userInfo?.created_at) }}
            </el-descriptions-item>
          </el-descriptions>
        </div>
      </el-col>
      
      <el-col :span="16">
        <div class="card">
          <h3 class="section-title">修改信息</h3>
          <el-form
            ref="formRef"
            :model="formData"
            :rules="formRules"
            label-width="100px"
            style="max-width: 500px;"
          >
            <el-form-item label="姓名" prop="full_name">
              <el-input v-model="formData.full_name" />
            </el-form-item>
            
            <el-form-item label="邮箱" prop="email">
              <el-input v-model="formData.email" />
            </el-form-item>
            
            <el-form-item label="科室">
              <el-input v-model="formData.department" />
            </el-form-item>
            
            <el-form-item label="联系电话">
              <el-input v-model="formData.phone" />
            </el-form-item>
            
            <el-form-item label="新密码">
              <el-input
                v-model="formData.password"
                type="password"
                placeholder="不修改请留空"
                show-password
              />
            </el-form-item>
            
            <el-form-item>
              <el-button type="primary" @click="handleSubmit" :loading="loading">
                保存修改
              </el-button>
              <el-button @click="resetForm">重置</el-button>
            </el-form-item>
          </el-form>
        </div>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { authApi } from '@/api'

const userStore = useUserStore()

const formRef = ref(null)
const loading = ref(false)

const formData = reactive({
  full_name: '',
  email: '',
  department: '',
  phone: '',
  password: ''
})

const formRules = {
  full_name: [
    { required: true, message: '请输入姓名', trigger: 'blur' }
  ],
  email: [
    { type: 'email', message: '请输入正确的邮箱地址', trigger: 'blur' }
  ],
  password: [
    { min: 6, message: '密码长度不能少于6位', trigger: 'blur' }
  ]
}

const formatDate = (date) => {
  return date ? dayjs(date).format('YYYY-MM-DD HH:mm') : '-'
}

function loadUserData() {
  const user = userStore.userInfo
  if (user) {
    formData.full_name = user.full_name
    formData.email = user.email || ''
    formData.department = user.department || ''
    formData.phone = user.phone || ''
  }
}

async function handleSubmit() {
  if (!formRef.value) return
  
  try {
    await formRef.value.validate()
    loading.value = true
    
    const updateData = { ...formData }
    if (!updateData.password) {
      delete updateData.password
    }
    
    await authApi.updateProfile(updateData)
    await userStore.fetchProfile()
    
    ElMessage.success('修改成功')
    formData.password = ''
  } catch (error) {
    console.error('Update error:', error)
  } finally {
    loading.value = false
  }
}

function resetForm() {
  loadUserData()
  formData.password = ''
}

onMounted(() => {
  loadUserData()
})
</script>

<style scoped lang="scss">
.profile-card {
  text-align: center;
  
  .avatar-section {
    margin-bottom: 20px;
    padding-bottom: 20px;
    border-bottom: 1px solid #e4e7ed;
    
    .user-name {
      margin: 15px 0 10px 0;
      font-size: 20px;
      font-weight: 600;
      color: #303133;
    }
    
    .user-role {
      margin: 0;
    }
  }
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin: 0 0 20px 0;
}
</style>
