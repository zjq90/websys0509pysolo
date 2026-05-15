<template>
  <div class="info-change-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>信息变更审核</span>
        </div>
      </template>
      
      <el-row :gutter="20" style="margin-bottom: 20px">
        <el-col :span="6">
          <el-input v-model="searchForm.keyword" placeholder="搜索学号/姓名" clearable>
            <template #append>
              <el-button icon="Search" @click="handleSearch" />
            </template>
          </el-input>
        </el-col>
        <el-col :span="6">
          <el-select v-model="searchForm.status" placeholder="审核状态" clearable style="width: 100%">
            <el-option label="待审核" value="待审核" />
            <el-option label="已通过" value="已通过" />
            <el-option label="已拒绝" value="已拒绝" />
          </el-select>
        </el-col>
        <el-col :span="6">
          <el-select v-model="searchForm.changeType" placeholder="变更类型" clearable style="width: 100%">
            <el-option label="基本信息" value="基本信息" />
            <el-option label="联系信息" value="联系信息" />
            <el-option label="学业信息" value="学业信息" />
          </el-select>
        </el-col>
        <el-col :span="6">
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-col>
      </el-row>
      
      <el-table :data="auditList" border stripe>
        <el-table-column prop="applyDate" label="申请日期" width="120" />
        <el-table-column prop="studentId" label="学号" width="120" />
        <el-table-column prop="studentName" label="姓名" width="100" />
        <el-table-column prop="changeType" label="变更类型" width="120">
          <template #default="{ row }">
            <el-tag type="info">{{ row.changeType }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="changeContent" label="变更内容" show-overflow-tooltip>
          <template #default="{ row }">
            <div v-if="row.oldValue && row.newValue">
              <span style="color: #f56c6c; text-decoration: line-through">
                {{ row.oldValue }}
              </span>
              <el-icon style="margin: 0 8px"><ArrowRight /></el-icon>
              <span style="color: #67c23a">{{ row.newValue }}</span>
            </div>
            <span v-else>{{ row.changeContent }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="reason" label="变更原因" show-overflow-tooltip />
        <el-table-column prop="status" label="审核状态" width="100">
          <template #default="{ row }">
            <el-tag :type="getStatusColor(row.status)">
              {{ row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button size="small" @click="handleView(row)">查看详情</el-button>
            <el-button
              v-if="row.status === '待审核'"
              size="small"
              type="success"
              @click="handleApprove(row)"
            >
              通过
            </el-button>
            <el-button
              v-if="row.status === '待审核'"
              size="small"
              type="danger"
              @click="handleReject(row)"
            >
              拒绝
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.currentPage"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end"
      />
    </el-card>
    
    <el-dialog v-model="showDetailDialog" title="变更详情" width="700px">
      <el-descriptions :column="2" border v-if="currentRecord">
        <el-descriptions-item label="申请日期" :span="2">
          {{ currentRecord.applyDate }}
        </el-descriptions-item>
        <el-descriptions-item label="学号">{{ currentRecord.studentId }}</el-descriptions-item>
        <el-descriptions-item label="姓名">{{ currentRecord.studentName }}</el-descriptions-item>
        <el-descriptions-item label="变更类型">{{ currentRecord.changeType }}</el-descriptions-item>
        <el-descriptions-item label="审核状态">
          <el-tag :type="getStatusColor(currentRecord.status)">
            {{ currentRecord.status }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="变更内容" :span="2">
          <div v-if="currentRecord.oldValue && currentRecord.newValue">
            <p>原值: <span style="color: #f56c6c; text-decoration: line-through">{{ currentRecord.oldValue }}</span></p>
            <p>新值: <span style="color: #67c23a">{{ currentRecord.newValue }}</span></p>
          </div>
          <span v-else>{{ currentRecord.changeContent }}</span>
        </el-descriptions-item>
        <el-descriptions-item label="变更原因" :span="2">
          {{ currentRecord.reason }}
        </el-descriptions-item>
        <el-descriptions-item v-if="currentRecord.approver" label="审核人">
          {{ currentRecord.approver }}
        </el-descriptions-item>
        <el-descriptions-item v-if="currentRecord.approveDate" label="审核日期">
          {{ currentRecord.approveDate }}
        </el-descriptions-item>
        <el-descriptions-item v-if="currentRecord.remark" label="审核意见" :span="2">
          {{ currentRecord.remark }}
        </el-descriptions-item>
      </el-descriptions>
      
      <div v-if="currentRecord && currentRecord.status === '待审核'" style="margin-top: 20px">
        <el-form :model="auditForm" label-width="80px">
          <el-form-item label="审核意见">
            <el-input
              v-model="auditForm.remark"
              type="textarea"
              :rows="3"
              placeholder="请输入审核意见（可选）"
            />
          </el-form-item>
        </el-form>
      </div>
      
      <template #footer>
        <el-button @click="showDetailDialog = false">关闭</el-button>
        <el-button v-if="currentRecord && currentRecord.status === '待审核'" type="danger" @click="confirmReject">
          拒绝
        </el-button>
        <el-button v-if="currentRecord && currentRecord.status === '待审核'" type="primary" @click="confirmApprove">
          通过
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { ArrowRight } from '@element-plus/icons-vue'

const showDetailDialog = ref(false)
const currentRecord = ref(null)

const searchForm = reactive({
  keyword: '',
  status: '',
  changeType: ''
})

const pagination = reactive({
  currentPage: 1,
  pageSize: 10,
  total: 5
})

const auditForm = reactive({
  remark: ''
})

const auditList = ref([
  {
    applyDate: '2024-10-01',
    studentId: '2024001',
    studentName: '张三',
    changeType: '基本信息',
    changeContent: '联系电话变更',
    oldValue: '13800000001',
    newValue: '13900000001',
    reason: '更换手机号',
    status: '待审核',
    approver: '',
    approveDate: '',
    remark: ''
  },
  {
    applyDate: '2024-09-28',
    studentId: '2024002',
    studentName: '李四',
    changeType: '联系信息',
    changeContent: '家庭住址变更',
    oldValue: '上海市浦东新区',
    newValue: '上海市徐汇区',
    reason: '家庭搬迁',
    status: '待审核',
    approver: '',
    approveDate: '',
    remark: ''
  },
  {
    applyDate: '2024-09-20',
    studentId: '2023001',
    studentName: '王五',
    changeType: '学业信息',
    changeContent: '导师信息变更',
    oldValue: '赵教授',
    newValue: '李教授',
    reason: '导师工作调动',
    status: '已通过',
    approver: '管理员',
    approveDate: '2024-09-21',
    remark: '情况属实，同意变更'
  },
  {
    applyDate: '2024-09-15',
    studentId: '2024001',
    studentName: '张三',
    changeType: '基本信息',
    changeContent: '政治面貌变更',
    oldValue: '共青团员',
    newValue: '中共党员',
    reason: '发展入党',
    status: '已通过',
    approver: '管理员',
    approveDate: '2024-09-16',
    remark: '已提交入党材料，审核通过'
  },
  {
    applyDate: '2024-09-10',
    studentId: '2024002',
    studentName: '李四',
    changeType: '基本信息',
    changeContent: '紧急联系人变更',
    oldValue: '李某（父亲）',
    newValue: '王某（母亲）',
    reason: '父亲工作繁忙',
    status: '已拒绝',
    approver: '管理员',
    approveDate: '2024-09-11',
    remark: '请提供亲属关系证明材料'
  }
])

const getStatusColor = (status) => {
  const colorMap = {
    '待审核': 'warning',
    '已通过': 'success',
    '已拒绝': 'danger'
  }
  return colorMap[status] || 'info'
}

const handleSearch = () => {
  ElMessage.info('查询功能已触发')
}

const handleReset = () => {
  searchForm.keyword = ''
  searchForm.status = ''
  searchForm.changeType = ''
  ElMessage.info('已重置查询条件')
}

const handleView = (row) => {
  currentRecord.value = row
  auditForm.remark = ''
  showDetailDialog.value = true
}

const handleApprove = (row) => {
  currentRecord.value = row
  auditForm.remark = ''
  showDetailDialog.value = true
}

const handleReject = (row) => {
  currentRecord.value = row
  auditForm.remark = ''
  showDetailDialog.value = true
}

const confirmApprove = () => {
  if (currentRecord.value) {
    currentRecord.value.status = '已通过'
    currentRecord.value.approver = '管理员'
    currentRecord.value.approveDate = new Date().toISOString().split('T')[0]
    currentRecord.value.remark = auditForm.remark || '信息属实，同意变更'
    showDetailDialog.value = false
    ElMessage.success('审核通过，信息已更新')
  }
}

const confirmReject = () => {
  if (!auditForm.remark) {
    ElMessage.warning('请输入拒绝原因')
    return
  }
  if (currentRecord.value) {
    currentRecord.value.status = '已拒绝'
    currentRecord.value.approver = '管理员'
    currentRecord.value.approveDate = new Date().toISOString().split('T')[0]
    currentRecord.value.remark = auditForm.remark
    showDetailDialog.value = false
    ElMessage.info('已拒绝该变更申请')
  }
}
</script>

<style scoped>
.info-change-container {
  padding: 20px;
}

.card-header {
  font-size: 18px;
  font-weight: bold;
}
</style>
