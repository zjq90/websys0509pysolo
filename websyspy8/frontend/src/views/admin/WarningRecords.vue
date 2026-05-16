<template>
  <div class="warning-records-page">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>预警记录管理</span>
          <el-button type="success" @click="exportExcel">
            <el-icon><Download /></el-icon>
            导出Excel
          </el-button>
        </div>
      </template>

      <el-form :inline="true" :model="searchForm">
        <el-form-item label="预警事项">
          <el-select v-model="searchForm.warning_item_id" placeholder="请选择" clearable>
            <el-option v-for="item in warningItems" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="searchForm.category" placeholder="请选择" clearable>
            <el-option label="成绩" value="成绩" />
            <el-option label="进度" value="进度" />
            <el-option label="论文" value="论文" />
            <el-option label="考勤" value="考勤" />
          </el-select>
        </el-form-item>
        <el-form-item label="是否已读">
          <el-select v-model="searchForm.is_read" placeholder="请选择" clearable>
            <el-option label="是" :value="true" />
            <el-option label="否" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item label="院系">
          <el-input v-model="searchForm.department" placeholder="请输入院系" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadRecords">搜索</el-button>
          <el-button @click="resetSearch">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table :data="records" style="width: 100%" v-loading="loading">
        <el-table-column prop="title" label="标题" width="200" />
        <el-table-column prop="content" label="内容" show-overflow-tooltip />
        <el-table-column prop="category" label="分类" width="100">
          <template #default="{ row }">
            <el-tag :type="getCategoryType(row.category)">{{ row.category }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="学生信息" width="200">
          <template #default="{ row }">
            <div>{{ row.student?.name }} ({{ row.student?.student_id }})</div>
            <div style="color: #999; font-size: 12px;">{{ row.student?.department }}</div>
          </template>
        </el-table-column>
        <el-table-column prop="send_time" label="发送时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.send_time) }}
          </template>
        </el-table-column>
        <el-table-column prop="is_read" label="已读" width="80">
          <template #default="{ row }">
            <el-tag :type="row.is_read ? 'success' : 'warning'">{{ row.is_read ? '是' : '否' }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === '已处理' ? 'success' : 'warning'">{{ row.status }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="viewDetail(row)">详情</el-button>
            <el-button v-if="row.status !== '已处理'" size="small" type="success" @click="handleRecord(row)">处理</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showDetailDialog" title="预警详情" width="600px">
      <el-descriptions :column="1" border v-if="currentRecord">
        <el-descriptions-item label="标题">{{ currentRecord.title }}</el-descriptions-item>
        <el-descriptions-item label="内容">{{ currentRecord.content }}</el-descriptions-item>
        <el-descriptions-item label="分类">{{ currentRecord.category }}</el-descriptions-item>
        <el-descriptions-item label="学生">{{ currentRecord.student?.name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ currentRecord.student?.student_id }}</el-descriptions-item>
        <el-descriptions-item label="院系">{{ currentRecord.student?.department }}</el-descriptions-item>
        <el-descriptions-item label="发送时间">{{ formatDate(currentRecord.send_time) }}</el-descriptions-item>
        <el-descriptions-item label="是否已读">{{ currentRecord.is_read ? '是' : '否' }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ currentRecord.status }}</el-descriptions-item>
        <el-descriptions-item v-if="currentRecord.handle_time" label="处理时间">{{ formatDate(currentRecord.handle_time) }}</el-descriptions-item>
        <el-descriptions-item v-if="currentRecord.handle_note" label="处理备注">{{ currentRecord.handle_note }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>

    <el-dialog v-model="showHandleDialog" title="处理预警" width="500px">
      <el-form :model="handleForm" label-width="100px">
        <el-form-item label="处理备注">
          <el-input v-model="handleForm.note" type="textarea" :rows="4" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showHandleDialog = false">取消</el-button>
        <el-button type="primary" @click="submitHandle">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const records = ref([])
const warningItems = ref([])
const loading = ref(false)
const showDetailDialog = ref(false)
const showHandleDialog = ref(false)
const currentRecord = ref(null)
const currentRecordId = ref(null)

const searchForm = ref({
  warning_item_id: null,
  category: '',
  is_read: null,
  department: ''
})

const handleForm = ref({
  note: ''
})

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

const loadRecords = async () => {
  loading.value = true
  try {
    const params = { ...searchForm.value }
    Object.keys(params).forEach(key => {
      if (!params[key] && params[key] !== 0) delete params[key]
    })
    records.value = await request({
      url: '/warning/records',
      method: 'get',
      params
    })
  } catch (error) {
    console.error('加载预警记录失败:', error)
  } finally {
    loading.value = false
  }
}

const loadWarningItems = async () => {
  try {
    warningItems.value = await request({ url: '/warning/items', method: 'get' })
  } catch (error) {
    console.error('加载预警事项失败:', error)
  }
}

const resetSearch = () => {
  searchForm.value = { warning_item_id: null, category: '', is_read: null, department: '' }
  loadRecords()
}

const viewDetail = (row) => {
  currentRecord.value = row
  showDetailDialog.value = true
}

const handleRecord = (row) => {
  currentRecordId.value = row.id
  handleForm.value.note = ''
  showHandleDialog.value = true
}

const submitHandle = async () => {
  try {
    await request({
      url: `/warning/records/${currentRecordId.value}/handle`,
      method: 'put',
      params: { handle_note: handleForm.value.note }
    })
    ElMessage.success('处理成功')
    showHandleDialog.value = false
    loadRecords()
  } catch (error) {
    console.error('处理失败:', error)
  }
}

const exportExcel = async () => {
  try {
    const params = { ...searchForm.value }
    Object.keys(params).forEach(key => {
      if (!params[key] && params[key] !== 0) delete params[key]
    })
    const response = await request({
      url: '/warning/records/export',
      method: 'get',
      params,
      responseType: 'blob'
    })
    const blob = new Blob([response])
    const url = window.URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = `预警记录_${new Date().getTime()}.xlsx`
    link.click()
    window.URL.revokeObjectURL(url)
    ElMessage.success('导出成功')
  } catch (error) {
    console.error('导出失败:', error)
  }
}

onMounted(() => {
  loadWarningItems()
  loadRecords()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
