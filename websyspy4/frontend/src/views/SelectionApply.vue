<template>
  <div class="selection-apply">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>导师申请</span>
        </div>
      </template>
      
      <el-form :model="form" label-width="120px" style="max-width: 600px;">
        <el-form-item label="选择互选计划">
          <el-select v-model="form.schedule_id" placeholder="请选择互选计划" style="width: 100%;">
            <el-option
              v-for="schedule in schedules"
              :key="schedule.id"
              :label="schedule.name"
              :value="schedule.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="选择导师">
          <el-select v-model="form.supervisor_id" placeholder="请选择导师" style="width: 100%;">
            <el-option
              v-for="supervisor in supervisors"
              :key="supervisor.id"
              :label="supervisor.user?.real_name"
              :value="supervisor.id"
            />
          </el-select>
        </el-form-item>
        
        <el-form-item label="志愿优先级">
          <el-radio-group v-model="form.priority">
            <el-radio :label="1">第一志愿</el-radio>
            <el-radio :label="2">第二志愿</el-radio>
            <el-radio :label="3">第三志愿</el-radio>
          </el-radio-group>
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
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import api from '@/utils/request'

const loading = ref(false)
const schedules = ref([])
const supervisors = ref([])

const form = reactive({
  schedule_id: null,
  supervisor_id: null,
  priority: 1
})

const fetchSchedules = async () => {
  try {
    const res = await api.get('/selection/schedules')
    schedules.value = res.filter(s => s.status === 'active')
  } catch (error) {
    console.error('获取互选计划失败:', error)
  }
}

const fetchSupervisors = async () => {
  try {
    const res = await api.get('/supervisors')
    supervisors.value = res.filter(s => s.is_selected)
  } catch (error) {
    console.error('获取导师列表失败:', error)
  }
}

const handleSubmit = async () => {
  if (!form.schedule_id || !form.supervisor_id) {
    ElMessage.warning('请填写完整信息')
    return
  }
  
  loading.value = true
  try {
    await api.post('/selection/apply', form)
    ElMessage.success('申请提交成功')
    handleReset()
  } catch (error) {
    console.error('提交申请失败:', error)
  } finally {
    loading.value = false
  }
}

const handleReset = () => {
  form.schedule_id = null
  form.supervisor_id = null
  form.priority = 1
}

onMounted(() => {
  fetchSchedules()
  fetchSupervisors()
})
</script>

<style scoped lang="scss">
.card-header {
  font-weight: 600;
}
</style>
