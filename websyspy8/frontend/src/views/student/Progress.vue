<template>
  <div class="student-progress-page">
    <el-card>
      <template #header>
        <span>我的进度</span>
      </template>

      <el-table :data="processes" style="width: 100%" v-loading="loading">
        <el-table-column prop="process_name" label="流程名称" width="150" />
        <el-table-column prop="process_type" label="流程类型" width="120">
          <template #default="{ row }">
            <el-tag :type="row.process_type === 'thesis' ? 'primary' : 'success'">
              {{ row.process_type === 'thesis' ? '论文答辩' : '查重评审' }}
            </el-tag>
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
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="viewDetail(row)">查看详情</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showDetailDialog" title="流程详情" width="800px">
      <el-descriptions :column="2" border v-if="currentProcess">
        <el-descriptions-item label="流程名称">{{ currentProcess.process_name }}</el-descriptions-item>
        <el-descriptions-item label="流程类型">{{ currentProcess.process_type === 'thesis' ? '论文答辩' : '查重评审' }}</el-descriptions-item>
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
        </el-timeline-item>
      </el-timeline>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import request from '@/utils/request'

const processes = ref([])
const stages = ref([])
const loading = ref(false)
const showDetailDialog = ref(false)
const currentProcess = ref(null)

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
    processes.value = await request({
      url: '/progress/processes',
      method: 'get'
    })
  } catch (error) {
    console.error('加载流程失败:', error)
  } finally {
    loading.value = false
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

onMounted(() => {
  loadProcesses()
})
</script>

<style scoped>
</style>
