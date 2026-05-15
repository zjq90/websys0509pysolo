<template>
  <div class="defense-apply">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>答辩申请</span>
        </div>
      </template>
      
      <el-form :model="form" label-width="120px" style="max-width: 700px;">
        <el-form-item label="答辩类型">
          <el-select v-model="form.defense_type" placeholder="请选择答辩类型" style="width: 100%;">
            <el-option label="毕业论文答辩" value="thesis" />
            <el-option label="开题报告答辩" value="proposal" />
            <el-option label="中期检查答辩" value="midterm" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="论文题目">
          <el-input v-model="form.thesis_title" placeholder="请输入论文题目" />
        </el-form-item>
        
        <el-form-item label="论文摘要">
          <el-input
            v-model="form.thesis_abstract"
            type="textarea"
            :rows="4"
            placeholder="请输入论文摘要"
          />
        </el-form-item>
        
        <el-form-item label="申请日期">
          <el-date-picker
            v-model="form.application_date"
            type="date"
            placeholder="选择日期"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="预计答辩日期">
          <el-date-picker
            v-model="form.defense_date"
            type="date"
            placeholder="选择日期"
            style="width: 100%;"
          />
        </el-form-item>
        
        <el-form-item label="答辩地点">
          <el-input v-model="form.defense_location" placeholder="请输入答辩地点" />
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">提交申请</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/request'

const loading = ref(false)

const form = reactive({
  defense_type: '',
  thesis_title: '',
  thesis_abstract: '',
  application_date: '',
  defense_date: '',
  defense_location: ''
})

const handleSubmit = async () => {
  if (!form.defense_type || !form.thesis_title) {
    ElMessage.warning('请填写必填信息')
    return
  }
  
  loading.value = true
  try {
    await api.post('/defenses', form)
    ElMessage.success('申请提交成功')
    handleReset()
  } catch (error) {
    console.error('提交申请失败:', error)
  } finally {
    loading.value = false
  }
}

const handleReset = () => {
  form.defense_type = ''
  form.thesis_title = ''
  form.thesis_abstract = ''
  form.application_date = ''
  form.defense_date = ''
  form.defense_location = ''
}
</script>

<style scoped lang="scss">
.card-header {
  font-weight: 600;
}
</style>
