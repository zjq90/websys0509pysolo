<template>
  <div class="joint-training-page">
    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>联合培养单位</span>
              <el-button type="primary" size="small" @click="showUnitDialog = true">添加单位</el-button>
            </div>
          </template>
          <el-table :data="units" style="width: 100%" v-loading="loading">
            <el-table-column prop="code" label="单位代码" width="120" />
            <el-table-column prop="name" label="单位名称" width="200" />
            <el-table-column prop="contact_person" label="联系人" width="100" />
            <el-table-column prop="contact_phone" label="联系电话" width="120" />
            <el-table-column prop="is_active" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="row.is_active ? 'success' : 'info'">
                  {{ row.is_active ? '启用' : '停用' }}
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <span>成绩同步</span>
          </template>
          <el-form :model="syncForm" label-width="100px">
            <el-form-item label="学号">
              <el-input v-model="syncForm.student_no" placeholder="请输入学生学号" />
            </el-form-item>
            <el-form-item label="课程代码">
              <el-input v-model="syncForm.course_code" placeholder="请输入课程代码" />
            </el-form-item>
            <el-form-item label="课程名称">
              <el-input v-model="syncForm.course_name" placeholder="请输入课程名称" />
            </el-form-item>
            <el-form-item label="学分">
              <el-input-number v-model="syncForm.credits" :min="0.5" :max="10" :step="0.5" style="width: 100%" />
            </el-form-item>
            <el-form-item label="分数">
              <el-input-number v-model="syncForm.score" :min="0" :max="100" style="width: 100%" />
            </el-form-item>
            <el-form-item label="学期">
              <el-select v-model="syncForm.semester" style="width: 100%">
                <el-option label="2024春季" value="2024春季" />
                <el-option label="2024秋季" value="2024秋季" />
                <el-option label="2025春季" value="2025春季" />
              </el-select>
            </el-form-item>
            <el-form-item label="单位代码">
              <el-select v-model="syncForm.unit_code" style="width: 100%">
                <el-option v-for="unit in units" :key="unit.id" :label="unit.code" :value="unit.code" />
              </el-select>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="syncGrade">同步成绩</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
    </el-row>
    
    <el-dialog v-model="showUnitDialog" title="添加联合培养单位" width="600px">
      <el-form :model="unitForm" label-width="100px">
        <el-form-item label="单位代码" prop="code">
          <el-input v-model="unitForm.code" />
        </el-form-item>
        <el-form-item label="单位名称" prop="name">
          <el-input v-model="unitForm.name" />
        </el-form-item>
        <el-form-item label="联系人" prop="contact_person">
          <el-input v-model="unitForm.contact_person" />
        </el-form-item>
        <el-form-item label="联系电话" prop="contact_phone">
          <el-input v-model="unitForm.contact_phone" />
        </el-form-item>
        <el-form-item label="地址" prop="address">
          <el-input v-model="unitForm.address" type="textarea" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showUnitDialog = false">取消</el-button>
        <el-button type="primary" @click="saveUnit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const loading = ref(false)
const units = ref([])
const showUnitDialog = ref(false)

const unitForm = reactive({
  code: '',
  name: '',
  contact_person: '',
  contact_phone: '',
  address: ''
})

const syncForm = reactive({
  student_no: '',
  course_code: '',
  course_name: '',
  credits: 3,
  score: 0,
  semester: '2024春季',
  unit_code: ''
})

const loadUnits = async () => {
  loading.value = true
  try {
    units.value = await request.get('/joint-training/units')
  } catch (error) {
    ElMessage.error('加载单位列表失败')
  } finally {
    loading.value = false
  }
}

const saveUnit = async () => {
  try {
    await request.post('/joint-training/units', unitForm)
    ElMessage.success('添加成功')
    showUnitDialog.value = false
    loadUnits()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const syncGrade = async () => {
  try {
    await request.post('/joint-training/grades/sync', syncForm)
    ElMessage.success('成绩同步成功')
    Object.assign(syncForm, {
      student_no: '',
      course_code: '',
      course_name: '',
      credits: 3,
      score: 0,
      semester: '2024春季',
      unit_code: ''
    })
  } catch (error) {
    ElMessage.error('同步失败')
  }
}

onMounted(() => {
  loadUnits()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
