<template>
  <div class="student-warnings-page">
    <el-card>
      <template #header>
        <span>我的预警</span>
      </template>

      <el-table :data="warnings" style="width: 100%" v-loading="loading">
        <el-table-column prop="title" label="标题" width="200" />
        <el-table-column prop="content" label="内容" show-overflow-tooltip />
        <el-table-column prop="category" label="分类" width="100">
          <template #default="{ row }">
            <el-tag :type="getCategoryType(row.category)">{{ row.category }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="send_time" label="发送时间" width="180">
          <template #default="{ row }">{{ formatDate(row.send_time) }}</template>
        </el-table-column>
        <el-table-column prop="is_read" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_read ? 'success' : 'warning'">{{ row.is_read ? '已读' : '未读' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="处理状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === '已处理' ? 'success' : 'warning'">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button v-if="!row.is_read" size="small" type="primary" @click="markAsRead(row)">标记已读</el-button>
            <el-button size="small" @click="viewDetail(row)">详情</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showDetailDialog" title="预警详情" width="600px">
      <el-descriptions :column="1" border v-if="currentWarning">
        <el-descriptions-item label="标题">{{ currentWarning.title }}</el-descriptions-item>
        <el-descriptions-item label="内容">{{ currentWarning.content }}</el-descriptions-item>
        <el-descriptions-item label="分类">{{ currentWarning.category }}</el-descriptions-item>
        <el-descriptions-item label="发送时间">{{ formatDate(currentWarning.send_time) }}</el-descriptions-item>
        <el-descriptions-item label="是否已读">{{ currentWarning.is_read ? '是' : '否' }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ currentWarning.status }}</el-descriptions-item>
        <el-descriptions-item v-if="currentWarning.handle_note" label="处理备注">{{ currentWarning.handle_note }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const warnings = ref([])
const loading = ref(false)
const showDetailDialog = ref(false)
const currentWarning = ref(null)

const getCategoryType = (category) => {
  const types = {
    '成绩': 'danger',
    '进度': 'warning',
    '论文': 'info',
    '考勤': 'primary'
  }
  return types[category] || 'primary'
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const date = new Date(dateStr)
  return date.toLocaleString('zh-CN')
}

const loadWarnings = async () => {
  loading.value = true
  try {
    warnings.value = await request({
      url: '/warning/records',
      method: 'get'
    })
  } catch (error) {
    console.error('加载预警失败:', error)
  } finally {
    loading.value = false
  }
}

const markAsRead = async (row) => {
  try {
    await request({
      url: `/warning/records/${row.id}/read`,
      method: 'put'
    })
    ElMessage.success('标记成功')
    loadWarnings()
  } catch (error) {
    console.error('标记失败:', error)
  }
}

const viewDetail = (row) => {
  currentWarning.value = row
  showDetailDialog.value = true
  if (!row.is_read) {
    markAsRead(row)
  }
}

onMounted(() => {
  loadWarnings()
})
</script>

<style scoped>
</style>
