<template>
  <div class="progress-processes-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>进度流程管理</span>
          <el-button type="primary" @click="showInitDialog = true">
            <el-icon><Plus /></el-icon>
            初始化流程
          </el-button>
        </div>
      </template>

      <el-form :inline="true" :model="searchForm">
        <el-form-item label="流程类型">
          <el-select v-model="searchForm.process_type" placeholder="请选择" clearable>
            <el-option label="论文答辩" value="thesis" />
            <el-option label="查重评审" value="review" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="searchForm.status" placeholder="请选择" clearable>
            <el-option label="进行中" value="进行中" />
            <el-option label="已完成" value="已完成" />
            <el-option label="已取消" value="已取消" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadProcesses">搜索</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table :data="processes" style="width: 100%" v-loading="loading">
        <el-table-column prop="process_name" label="流程名称" width="150" />
        <el-table-column prop="process_type" label="流程类型" width="120">
          <template #default="{ row }">
            <el-tag :type="row.process_type === 'thesis' ? 'primary' : 'success'">
              {{ row.process_type === 'thesis' ? '论文答辩' : '查重评审' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="学生信息" width="200">
          <template #default="{ row }">
            <div>{{ row.student?.name }}</div>
            <div style="color: #999; font-size: 12px;">{{ row.student?.student_id }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="current_stage" label="当前阶段" width="150" />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="start_time" label="开始时间" width="180">
          <template #default="{ row }">{{ formatDate(row.start_time) }}</template>
        </el-table-column>
        <el-table-column prop="actual_end_time" label="结束时间" width="180">
          <template #default="{ row }">{{ formatDate(row.actual_end_time) }}</template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="viewDetail(row)">查看详情</el-button>
            <el-button v-if="row.status !== '已完成'" size="small" type="danger" @click="cancelProcess(row)">取消</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showDetailDialog" title="流程详情" width="800px">
      <el-descriptions :column="2" border v-if="currentProcess">
        <el-descriptions-item label="流程名称">{{ currentProcess.process_name }}</el-descriptions-item>
        <el-descriptions-item label="流程类型">{{ currentProcess.process_type === 'thesis' ? '论文答辩' : '查重评审' }}</el-descriptions-item>
        <el-descriptions-item label="学生">{{ currentProcess.student?.name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ currentProcess.student?.student_id }}</el-descriptions-item>
        <el-descriptions-item label="当前阶段">{{ currentProcess.current_stage }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ currentProcess.status }}</el-descriptions-item>
      </el-descriptions>

      <el-timeline style="margin-top: 20px;">
        <el-timeline-item
          v-for="(stage, index) in stages"
          :key="stage.id"
          :timestamp="stage.end_time || stage.start_time || '待定'"
          :type="getStageTimelineType(stage.status)"
          :color="getStageColor(stage.status)"
          placement="top"
        >
          <div style="font-weight: bold; margin-bottom: 5px;">{{ stage.stage_name }}</div>
          <div style="color: #909399; font-size: 12px;">
            状态: {{ stage.status }}
            <span v-if="stage.handler_name"> | 办理人: {{ stage.handler_name }}</span>
          </div>
          <div v-if="stage.note" style="margin-top: 5px; color: #606266;">备注: {{ stage.note }}</div>
          <div v-if="stage.status === '进行中'" style="margin-top: 10px;">
            <el-button size="small" type="success" @click="completeStage(stage)">完成此阶段</el-button>
          </div>
        </el-timeline-item>
      </el-timeline>
    </el-dialog>

    <el-dialog v-model="showInitDialog" title="初始化流程" width="500px">
      <el-form :model="initForm" label-width="100px">
        <el-form-item label="学生">
          <el-select v-model="initForm.student_id" placeholder="请选择学生" style="width: 100%;">
            <el-option v-for="student in students" :key="student.id" :label="`${student.name} (${student.student_id})`" :value="student.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="流程类型">
          <el-radio-group v-model="initForm.type">
            <el-radio value="thesis">论文答辩</el-radio>
            <el-radio value="review">查重评审</el-radio>
          </el-radio-group>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showInitDialog = false">取消</el-button>
        <el-button type="primary" @click="submitInit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="showCompleteDialog" title="完成阶段" width="500px">
      <el-form :model="completeForm" label-width="100px">
        <el-form-item label="备注">
          <el-input v-model="completeForm.note" type="textarea" :rows="4" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showCompleteDialog = false">取消</el-button>
        <el-button type="primary" @click="submitComplete">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/utils/request'

const processes = ref([])
const students = ref([])
const stages = ref([])
const loading = ref(false)
const showDetailDialog = ref(false)
const showInitDialog = ref(false)
const showCompleteDialog = ref(false)
const currentProcess = ref(null)
const currentStageId = ref(null)

const searchForm = ref({
  process_type: '',
  status: ''
})

const initForm = ref({
  student_id: null,
  type: 'thesis'
})

const completeForm = ref({
  note: ''
})

const getStatusType = (status) => {
  const types = {
    '进行中': 'primary',
    '已完成': 'success',
    '已取消': 'danger'
  }
  return types[status] || 'info'
}

const getStageTimelineType = (status) => {
  if (status === '已完成') return 'success'
  if (status === '进行中') return 'primary'
  return ''
}

const getStageColor = (status) => {
  if (status === '已完成') return '#67c23a'
  if (status === '进行中') return '#409eff'
  return '#c0c4cc'
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN')
}

const loadProcesses = async () => {
  loading.value = true
  try {
    const params = { ...searchForm.value }
    Object.keys(params).forEach(key => {
      if (!params[key]) delete params[key]
    })
    processes.value = await request({
      url: '/progress/processes',
      method: 'get',
      params
    })
  } catch (error) {
    console.error('加载流程失败:', error)
  } finally {
    loading.value = false
  }
}

const loadStudents = async () => {
  try {
    students.value = await request({ url: '/students', method: 'get' })
  } catch (error) {
    console.error('加载学生失败:', error)
  }
}

const viewDetail = async (row) => {
  currentProcess.value = row
  try {
    const response = await request({
      url: `/progress/processes/${row.id}`,
      method: 'get'
    })
    stages.value = response.stages
    showDetailDialog.value = true
  } catch (error) {
    console.error('加载阶段详情失败:', error)
  }
}

const cancelProcess = async (row) => {
  try {
    await ElMessageBox.confirm(`确定要取消此流程吗?`, '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await request({
      url: `/progress/processes/${row.id}`,
      method: 'delete'
    })
    ElMessage.success('取消成功')
    loadProcesses()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('取消失败:', error)
    }
  }
}

const submitInit = async () => {
  if (!initForm.value.student_id) {
    ElMessage.warning('请选择学生')
    return
  }
  try {
    const url = initForm.value.type === 'thesis' ? '/progress/thesis/init' : '/progress/review/init'
    await request({
      url,
      method: 'post',
      params: { student_id: initForm.value.student_id }
    })
    ElMessage.success('初始化成功')
    showInitDialog.value = false
    loadProcesses()
  } catch (error) {
    console.error('初始化失败:', error)
  }
}

const completeStage = (stage) => {
  currentStageId.value = stage.id
  completeForm.value.note = ''
  showCompleteDialog.value = true
}

const submitComplete = async () => {
  try {
    await request({
      url: `/progress/stages/${currentStageId.value}/complete`,
      method: 'put',
      params: { note: completeForm.value.note }
    })
    ElMessage.success('阶段完成')
    showCompleteDialog.value = false
    if (currentProcess.value) {
      viewDetail(currentProcess.value)
    }
    loadProcesses()
  } catch (error) {
    console.error('完成阶段失败:', error)
  }
}

const resetSearch = () => {
  searchForm.value = { process_type: '', status: '' }
  loadProcesses()
}

onMounted(() => {
  loadProcesses()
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
