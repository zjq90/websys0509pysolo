<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">请假审批</h2>
    </div>
    
    <el-card>
      <el-form :inline="true" :model="filters" class="filter-form">
        <el-form-item label="状态">
          <el-select v-model="filters.status" placeholder="全部" clearable style="width: 150px;">
            <el-option label="待审批" value="pending" />
            <el-option label="已批准" value="approved" />
            <el-option label="已拒绝" value="rejected" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchLeaves" :icon="Search">搜索</el-button>
          <el-button @click="resetFilters" :icon="Refresh">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="leaveList" stripe v-loading="loading">
        <el-table-column prop="user_name" label="姓名" width="120" />
        <el-table-column prop="student_id" label="学号" width="150" />
        <el-table-column prop="department" label="科室" width="150" />
        <el-table-column prop="leave_type" label="请假类型" width="120" />
        <el-table-column prop="start_date" label="开始日期" width="120" />
        <el-table-column prop="end_date" label="结束日期" width="120" />
        <el-table-column prop="days" label="天数" width="80" align="center" />
        <el-table-column prop="reason" label="请假原因" min-width="200" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusType(row.status)" size="small">
              {{ getStatusText(row.status) }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="created_at" label="申请时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button v-if="row.status === 'pending'" type="success" size="small" @click="approve(row.id)">
              批准
            </el-button>
            <el-button v-if="row.status === 'pending'" type="danger" size="small" @click="reject(row.id)">
              拒绝
            </el-button>
            <el-button size="small" @click="viewDetail(row)">查看</el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end;"
        @size-change="fetchLeaves"
        @current-change="fetchLeaves"
      />
    </el-card>
    
    <el-dialog v-model="showDetail" title="请假详情" width="600px">
      <el-descriptions :column="2" border v-if="currentLeave">
        <el-descriptions-item label="申请人">{{ currentLeave.user_name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ currentLeave.student_id }}</el-descriptions-item>
        <el-descriptions-item label="科室">{{ currentLeave.department }}</el-descriptions-item>
        <el-descriptions-item label="请假类型">{{ currentLeave.leave_type }}</el-descriptions-item>
        <el-descriptions-item label="开始日期">{{ currentLeave.start_date }}</el-descriptions-item>
        <el-descriptions-item label="结束日期">{{ currentLeave.end_date }}</el-descriptions-item>
        <el-descriptions-item label="天数" :span="2">{{ currentLeave.days }} 天</el-descriptions-item>
        <el-descriptions-item label="请假原因" :span="2">{{ currentLeave.reason }}</el-descriptions-item>
        <el-descriptions-item label="状态" :span="2">
          <el-tag :type="getStatusType(currentLeave.status)">
            {{ getStatusText(currentLeave.status) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="附件" :span="2" v-if="currentLeave.attachment_url">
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
import { Search, Refresh } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import api from '@/utils/api'

const leaveList = ref([])
const loading = ref(false)
const showDetail = ref(false)
const currentLeave = ref(null)

const filters = ref({
  status: ''
})

const pagination = ref({
  page: 1,
  pageSize: 20,
  total: 0
})

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString('zh-CN')
}

const getStatusType = (status) => {
  const types = { pending: 'warning', approved: 'success', rejected: 'danger' }
  return types[status] || 'info'
}

const getStatusText = (status) => {
  const texts = { pending: '待审批', approved: '已批准', rejected: '已拒绝' }
  return texts[status] || status
}

const fetchLeaves = async () => {
  loading.value = true
  try {
    const res = await api.get('/leave', {
      params: {
        page: pagination.value.page,
        page_size: pagination.value.pageSize,
        status: filters.value.status
      }
    })
    leaveList.value = res.data.requests || res.data || []
    pagination.value.total = res.data.total || leaveList.value.length
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const approve = async (id) => {
  try {
    await ElMessageBox.confirm('确定批准该请假申请吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await api.post(`/leave/${id}/approve`, { approved: true })
    ElMessage.success('已批准')
    fetchLeaves()
  } catch (e) {
    if (e !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const reject = async (id) => {
  try {
    await ElMessageBox.confirm('确定拒绝该请假申请吗？', '确认', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await api.post(`/leave/${id}/approve`, { approved: false })
    ElMessage.success('已拒绝')
    fetchLeaves()
  } catch (e) {
    if (e !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const viewDetail = (row) => {
  currentLeave.value = row
  showDetail.value = true
}

const resetFilters = () => {
  filters.value = { status: '' }
  fetchLeaves()
}

onMounted(() => {
  fetchLeaves()
})
</script>
