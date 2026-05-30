<template>
  <div class="page-container">
    <div class="page-header">
      <h2>个人资料</h2>
      <el-button type="primary" @click="saveProfile">保存</el-button>
    </div>

    <el-card>
      <el-form :model="form" label-width="120px">
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="姓名">
              <el-input v-model="form.real_name" disabled />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学号">
              <el-input v-model="form.employee_id" disabled />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="邮箱">
              <el-input v-model="form.email" placeholder="请输入邮箱" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="电话">
              <el-input v-model="form.phone" placeholder="请输入电话" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="性别">
              <el-select v-model="form.gender" placeholder="请选择性别">
                <el-option label="男" value="男" />
                <el-option label="女" value="女" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="身份证号">
              <el-input v-model="form.id_card" placeholder="请输入身份证号" />
            </el-form-item>
          </el-col>
        </el-row>

        <el-divider>教育背景</el-divider>

        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="学历">
              <el-select v-model="form.education" placeholder="请选择学历">
                <el-option label="博士" value="博士" />
                <el-option label="硕士" value="硕士" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="学位">
              <el-select v-model="form.degree" placeholder="请选择学位">
                <el-option label="博士学位" value="博士学位" />
                <el-option label="硕士学位" value="硕士学位" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="毕业院校">
              <el-input v-model="form.graduation_school" placeholder="请输入毕业院校" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="毕业专业">
              <el-input v-model="form.graduation_major" placeholder="请输入毕业专业" />
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="毕业日期">
              <el-date-picker
                v-model="form.graduation_date"
                type="date"
                placeholder="请选择毕业日期"
                format="YYYY-MM-DD"
                value-format="YYYY-MM-DD"
                style="width: 100%"
              />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { studentApi } from '@/api'

const form = ref({
  real_name: '',
  employee_id: '',
  email: '',
  phone: '',
  gender: '',
  id_card: '',
  education: '',
  degree: '',
  graduation_school: '',
  graduation_major: '',
  graduation_date: ''
})

const loadProfile = async () => {
  try {
    const res = await studentApi.getProfile()
    Object.assign(form.value, res.data || {})
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const saveProfile = async () => {
  try {
    await studentApi.updateProfile(form.value)
    ElMessage.success('保存成功')
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

onMounted(() => {
  loadProfile()
})
</script>
