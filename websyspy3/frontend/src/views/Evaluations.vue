<template>
  <div class="evaluations-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>导师评价列表</span>
          <el-button type="primary" @click="showAddDialog = true">
            <el-icon><Plus /></el-icon> 添加评价
          </el-button>
        </div>
      </template>
      
      <el-table :data="evaluations" style="width: 100%" v-loading="loading">
        <el-table-column prop="student.user.real_name" label="学生姓名" width="120">
          <template #default="{ row }">
            {{ row.student?.user?.real_name }}
          </template>
        </el-table-column>
        <el-table-column prop="student.student_no" label="学号" width="120">
          <template #default="{ row }">
            {{ row.student?.student_no }}
          </template>
        </el-table-column>
        <el-table-column prop="semester" label="学期" width="120" />
        <el-table-column prop="content" label="评价内容" show-overflow-tooltip />
        <el-table-column prop="score" label="评分" width="100">
          <template #default="{ row }">
            <el-tag :type="getScoreType(row.score)">
              {{ row.score || '-' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template #default="{ row }">
            {{ new Date(row.created_at).toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="editEvaluation(row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteEvaluation(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
    
    <el-dialog v-model="showAddDialog" title="添加导师评价" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="学生" prop="student_id">
          <el-select v-model="formData.student_id" style="width: 100%" filterable>
            <el-option v-for="student in students" :key="student.id" :label="student.user.real_name" :value="student.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="学期" prop="semester">
          <el-select v-model="formData.semester" style="width: 100%">
            <el-option label="2024春季" value="2024春季" />
            <el-option label="2024秋季" value="2024秋季" />
            <el-option label="2025春季" value="2025春季" />
          </el-select>
        </el-form-item>
        <el-form-item label="评价内容" prop="content">
          <el-input v-model="formData.content" type="textarea" :rows="6" />
        </el-form-item>
        <el-form-item label="评分" prop="score">
          <el-input-number v-model="formData.score" :min="0" :max="100" style="width: 100%" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="saveEvaluation">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const loading = ref(false)
const evaluations = ref([])
const students = ref([])
const showAddDialog = ref(false)

const formData = reactive({
  student_id: null,
  semester: '2024春季',
  content: '',
  score: null
})

const getScoreType = (score) => {
  if (!score) return 'info'
  if (score >= 90) return 'success'
  if (score >= 60) return 'warning'
  return 'danger'
}

const loadEvaluations = async () => {
  loading.value = true
  try {
    evaluations.value = await request.get('/evaluations')
  } catch (error) {
    ElMessage.error('加载评价列表失败')
  } finally {
    loading.value = false
  }
}

const loadStudents = async () => {
  try {
    students.value = await request.get('/students')
  } catch (error) {
    console.error('加载学生列表失败:', error)
  }
}

const saveEvaluation = async () => {
  try {
    await request.post('/evaluations', formData)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadEvaluations()
  } catch (error) {
    ElMessage.error('添加失败')
  }
}

const editEvaluation = (row) => {
  ElMessage.info('编辑功能开发中...')
}

const deleteEvaluation = async (row) => {
  try {
    await ElMessageBox.confirm('确定要删除该评价吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request.delete(`/evaluations/${row.id}`)
    ElMessage.success('删除成功')
    loadEvaluations()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  loadEvaluations()
  loadStudents()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
