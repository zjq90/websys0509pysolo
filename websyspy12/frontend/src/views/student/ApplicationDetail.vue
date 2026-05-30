<template>
  <div class="page-container">
    <div class="page-header">
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回
      </el-button>
      <h2>申请详情</h2>
    </div>

    <el-card v-if="application">
      <el-descriptions title="基本信息" :column="2" border style="margin-bottom: 20px;">
        <el-descriptions-item label="申请编号">{{ application.id }}</el-descriptions-item>
        <el-descriptions-item label="招录计划">{{ application.plan_name }}</el-descriptions-item>
        <el-descriptions-item label="导师">{{ application.advisor_name }}</el-descriptions-item>
        <el-descriptions-item label="招录年份">{{ application.year }}</el-descriptions-item>
        <el-descriptions-item label="当前状态">
          <el-tag :type="getStatusType(application.status)">
            {{ getStatusText(application.status) }}
          </el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="当前阶段">
          <el-tag type="primary">{{ application.current_stage }}</el-tag>
        </el-descriptions-item>
        <el-descriptions-item label="申请时间" :span="2">{{ application.created_at }}</el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="个人信息" :column="2" border style="margin-bottom: 20px;">
        <el-descriptions-item label="姓名">{{ application.real_name }}</el-descriptions-item>
        <el-descriptions-item label="学号">{{ application.employee_id }}</el-descriptions-item>
        <el-descriptions-item label="邮箱">{{ application.email }}</el-descriptions-item>
        <el-descriptions-item label="电话">{{ application.phone }}</el-descriptions-item>
        <el-descriptions-item label="毕业院校">{{ application.graduation_school }}</el-descriptions-item>
        <el-descriptions-item label="毕业专业">{{ application.graduation_major }}</el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="科研成果" :column="1" border style="margin-bottom: 20px;">
        <el-descriptions-item label="发表论文">{{ application.papers }}</el-descriptions-item>
        <el-descriptions-item label="参与项目">{{ application.projects }}</el-descriptions-item>
        <el-descriptions-item label="专利成果">{{ application.patents }}</el-descriptions-item>
        <el-descriptions-item label="获奖情况">{{ application.awards }}</el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="上传材料" :column="2" border style="margin-bottom: 20px;">
        <el-descriptions-item label="附件列表" :span="2">
          <div v-if="attachments && attachments.length > 0">
            <div v-for="(item, index) in attachments" :key="index" class="attachment-item">
              <el-icon><Document /></el-icon>
              <span class="file-name">{{ item.file_name }}</span>
              <el-button type="primary" link size="small" @click="previewAttachment(item)">预览</el-button>
              <el-button type="danger" link size="small" @click="deleteAttachment(item)">删除</el-button>
            </div>
          </div>
          <el-empty v-else description="暂无附件" />
        </el-descriptions-item>
      </el-descriptions>

      <el-descriptions title="审批记录" :column="1" border>
        <el-descriptions-item label="审批流程">
          <el-timeline>
            <el-timeline-item
              v-for="(record, index) in approvalRecords"
              :key="index"
              :type="getRecordType(record.status)"
              :timestamp="record.approved_at"
            >
              <div class="approval-record">
                <span class="stage-name">{{ record.stage }}</span>
                <el-tag :type="getRecordType(record.status)" size="small">
                  {{ getRecordStatusText(record.status) }}
                </el-tag>
                <span v-if="record.approver_name" class="approver">审批人：{{ record.approver_name }}</span>
              </div>
              <p v-if="record.comment" class="comment">{{ record.comment }}</p>
            </el-timeline-item>
          </el-timeline>
        </el-descriptions-item>
      </el-descriptions>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowLeft, Document } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'
import { studentApi } from '@/api'

const route = useRoute()
const router = useRouter()
const application = ref(null)
const attachments = ref([])
const approvalRecords = ref([])

const loadApplicationDetail = async () => {
  try {
    const res = await studentApi.getApplicationDetail(route.params.id)
    application.value = res.data?.application
    attachments.value = res.data?.attachments || []
    approvalRecords.value = res.data?.approval_records || []
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const goBack = () => {
  router.back()
}

const getStatusType = (status) => {
  const types = {
    pending: 'warning',
    reviewing: 'info',
    interview: 'primary',
    final_review: 'primary',
    pre_admitted: 'success',
    admitted: 'success',
    rejected: 'danger'
  }
  return types[status] || 'info'
}

const getStatusText = (status) => {
  const texts = {
    pending: '待审核',
    reviewing: '资料初审',
    interview: '导师面试',
    final_review: '学院审核',
    pre_admitted: '预录用',
    admitted: '已录取',
    rejected: '已拒绝'
  }
  return texts[status] || status
}

const getRecordType = (status) => {
  const types = {
    approved: 'success',
    rejected: 'danger',
    pending: 'warning'
  }
  return types[status] || 'primary'
}

const getRecordStatusText = (status) => {
  const texts = {
    approved: '通过',
    rejected: '拒绝',
    pending: '待审批'
  }
  return texts[status] || status
}

const previewAttachment = (item) => {
  ElMessage.info('预览功能开发中')
}

const deleteAttachment = async (item) => {
  try {
    await studentApi.deleteAttachment(application.value.id, item.id)
    ElMessage.success('删除成功')
    loadApplicationDetail()
  } catch (error) {
    ElMessage.error('删除失败')
  }
}

onMounted(() => {
  loadApplicationDetail()
})
</script>

<style scoped>
.attachment-item {
  display: flex;
  align-items: center;
  padding: 8px 0;
  border-bottom: 1px solid #eee;
}

.attachment-item:last-child {
  border-bottom: none;
}

.file-name {
  margin-left: 8px;
  flex: 1;
}

.approval-record {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 5px;
}

.stage-name {
  font-weight: bold;
}

.approver {
  color: #909399;
  font-size: 12px;
}

.comment {
  margin: 0;
  color: #606266;
}
</style>
