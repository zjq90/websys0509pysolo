<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">我的请假</h2>
      <el-button type="primary" @click="goToApply">
        <el-icon><Plus /></el-icon>
        申请请假
      </el-button>
    </div>
    
    <el-card class="mb-20">
      <el-form :inline="true" :model="filters">
        <el-form-item label="状态">
          <el-select v-model="filters.status" placeholder="选择状态" clearable>
            <el-option label="待审批" value="待审批" />
            <el-option label="已同意" value="已同意" />
            <el-option label="已拒绝" value="已拒绝" />
            <el-option label="已销假" value="已销假" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="loadLeaves">
            <el-icon><Search /></el-icon>
            搜索
          </el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card>
      <el-table :data="leaves" stripe v-loading="loading">
        <el-table-column prop="leave_type_name" label="请假类型" width="120">
          <template #default="{ row }">
            <el-tag :color="row.color" size="small">
              {{ row.leave_type_name }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="start_date" label="开始日期" width="120" />
        <el-table-column prop="end_date" label="结束日期" width="120" />
        <el-table-column prop="days_count" label="天数" width="80">
          <template #default="{ row }">
            {{ row.days_count }}天
          </template>
        </el-table-column>
        <el-table-column prop="reason" label="原因" min-width="200" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)" size="small">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatDateTime(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button v-if="row.status === '待审批'" size="small" @click="cancelLeave(row.id)">撤销</el-button>
            <el-button size="small" type="primary" @click="viewDetail(row)">查看</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.page_size"
        :total="pagination.total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        class="mt-20"
        @size-change="loadLeaves"
        @current-change="loadLeaves"
      />
    </el-card>
    
    <el-dialog v-model="detailDialogVisible" title="请假详情" width="500px">
      <el-descriptions v-if="currentLeave" :column="1" border>
        <el-descriptions-item label="请假类型">
          <el-tag :color="currentLeave.color" size="small">
            {{ currentLeave.leave_type_name }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="开始日期">
          {{ currentLeave.start_date }}
        </el-descriptions-item>
        <el-descriptions-item label="结束日期">
          {{ currentLeave.end_date }}
        </el-descriptions-item>
        <el-descriptions-item label="请假天数">
          {{ currentLeave.days_count }}天
        </el-descriptions-item>
        <el-descriptions-item label="请假原因">
          {{ currentLeave.reason }}
        </el-descriptions-item>
        <el-descriptions-item label="申请状态">
          <el-tag :type="getStatusType(currentLeave.status)" size="small">
            {{ currentLeave.status }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="申请时间">
          {{ formatDateTime(currentLeave.created_at) }}
        </el-descriptions-item>
        <el-descriptions-item label="附件" v-if="currentLeave.attachment_url">
          <el-link :href="`http://localhost:8000${currentLeave.attachment_url}`" target="_blank" type="primary">
            查看附件
          </el-link>
        </el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

const router = useRouter()

const loading = ref(false)
const leaves = ref([])
const detailDialogVisible = ref(false)
const currentLeave = ref(null)

const filters = ref({
  status: ''
})

const pagination = ref({
  page: 1,
  page_size: 20,
  total: 0
})

const formatDateTime = (dateTimeStr) => {
  if (!dateTimeStr) return ''
  return dateTimeStr.replace('T', ' ').substring(0, 16)
}

const getStatusType = (status) => {
  const typeMap = {
    '待审批': 'warning',
    '已同意': 'success',
    '已拒绝': 'danger',
    '已销假': 'info'
  }
  return typeMap[status] || 'info'
}

const loadLeaves = async () => {
  loading.value = true
  try {
    const params = {
      page: pagination.value.page,
      page_size: pagination.value.page_size
    }
    if (filters.value.status) params.status = filters.value.status
    
    const res = await api.get('/leave/my-leaves', { params })
    leaves.value = res.leaves || []
    pagination.value.total = res.total || 0
  } catch (error) {
    ElMessage.error('加载请假记录失败')
  } finally {
    loading.value = false
  }
}

const resetFilters = () => {
  filters.value.status = ''
  pagination.value.page = 1
  loadLeaves()
}

const goToApply = () => {
  router.push('/leave/apply')
}

const cancelLeave = async (id) => {
  try {
    await ElMessageBox.confirm('确定要撤销该请假申请吗？', '提示', {
      type: 'warning'
    })
    await api.post(`/leave/${id}/cancel`)
    ElMessage.success('撤销成功')
    loadLeaves()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('撤销失败')
    }
  }
}

const viewDetail = (row) => {
  currentLeave.value = row
  detailDialogVisible.value = true
}

onMounted(() => {
  loadLeaves()
})
</script>
