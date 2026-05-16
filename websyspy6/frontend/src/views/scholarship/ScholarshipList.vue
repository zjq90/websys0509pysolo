<template>
  <div class="scholarship-list">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>奖学金类型列表</span>
          <el-button type="primary" v-if="isAdmin" @click="showAddDialog = true">
            添加类型
          </el-button>
        </div>
      </template>

      <el-table :data="scholarshipList" style="width: 100%">
        <el-table-column prop="name" label="名称" width="150" />
        <el-table-column prop="category" label="分类" width="120" />
        <el-table-column prop="amount" label="金额(元)" width="120">
          <template #default="scope">
            <span style="color: #f56c6c; font-weight: bold">{{ scope.row.amount }}</span>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="criteria" label="申请条件" show-overflow-tooltip />
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.is_active ? 'success' : 'info'">
              {{ scope.row.is_active ? '启用' : '停用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button type="primary" link size="small" @click="handleApply(scope.row)" v-if="!isAdmin">
              申请
            </el-button>
            <el-button type="success" link size="small" @click="handleEdit(scope.row)" v-if="isAdmin">
              编辑
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-card style="margin-top: 20px;">
      <template #header>
        <div class="card-header">
          <span>我的申请记录</span>
        </div>
      </template>

      <el-table :data="myApplications" style="width: 100%">
        <el-table-column prop="scholarship_type.name" label="奖学金类型" width="150" />
        <el-table-column prop="application_date" label="申请时间" width="180">
          <template #default="scope">
            {{ new Date(scope.row.application_date).toLocaleString() }}
          </template>
        </el-table-column>
        <el-table-column prop="reason" label="申请理由" show-overflow-tooltip />
        <el-table-column prop="status" label="状态" width="100">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="review_comment" label="审核意见" show-overflow-tooltip />
      </el-table>
    </el-card>

    <el-dialog v-model="showAddDialog" title="添加奖学金类型" width="600px">
      <el-form :model="formData" label-width="100px">
        <el-form-item label="名称">
          <el-input v-model="formData.name" />
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="formData.category" style="width: 100%">
            <el-option label="国家级" value="国家级" />
            <el-option label="省级" value="省级" />
            <el-option label="校级" value="校级" />
            <el-option label="社会捐助" value="社会捐助" />
          </el-select>
        </el-form-item>
        <el-form-item label="金额">
          <el-input-number v-model="formData.amount" :min="0" style="width: 100%" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="formData.description" type="textarea" :rows="3" />
        </el-form-item>
        <el-form-item label="申请条件">
          <el-input v-model="formData.criteria" type="textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showAddDialog = false">取消</el-button>
        <el-button type="primary" @click="submitForm">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="showApplyDialog" title="申请奖学金" width="500px">
      <el-form :model="applyForm" label-width="100px">
        <el-form-item label="奖学金类型">
          <el-input :value="currentScholarship?.name" disabled />
        </el-form-item>
        <el-form-item label="申请理由">
          <el-input v-model="applyForm.reason" type="textarea" :rows="5" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showApplyDialog = false">取消</el-button>
        <el-button type="primary" @click="submitApplication">提交申请</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'
import { useUserStore } from '@/store/user'

const { state } = useUserStore()
const isAdmin = computed(() => state.role === 'admin')

const scholarshipList = ref([])
const myApplications = ref([])
const showAddDialog = ref(false)
const showApplyDialog = ref(false)
const currentScholarship = ref(null)

const formData = ref({
  name: '',
  category: '',
  amount: 0,
  description: '',
  criteria: ''
})

const applyForm = ref({
  reason: ''
})

const getStatusType = (status) => {
  const typeMap = {
    '待审核': 'warning',
    '已通过': 'success',
    '已拒绝': 'danger'
  }
  return typeMap[status] || 'info'
}

const loadScholarships = async () => {
  try {
    const data = await request.get('/api/scholarship/types')
    scholarshipList.value = data
  } catch (error) {
    console.error('加载奖学金类型失败:', error)
  }
}

const loadMyApplications = async () => {
  try {
    const data = await request.get('/api/scholarship/applications')
    myApplications.value = data
  } catch (error) {
    console.error('加载申请记录失败:', error)
  }
}

const handleApply = (row) => {
  currentScholarship.value = row
  applyForm.value = { reason: '' }
  showApplyDialog.value = true
}

const handleEdit = (row) => {
  ElMessage.info('编辑功能')
}

const submitForm = async () => {
  try {
    await request.post('/api/scholarship/types', formData.value)
    ElMessage.success('添加成功')
    showAddDialog.value = false
    loadScholarships()
  } catch (error) {
    console.error('添加失败:', error)
  }
}

const submitApplication = async () => {
  try {
    await request.post('/api/scholarship/applications', {
      scholarship_type_id: currentScholarship.value.id,
      reason: applyForm.value.reason
    })
    ElMessage.success('申请提交成功')
    showApplyDialog.value = false
    loadMyApplications()
  } catch (error) {
    console.error('申请失败:', error)
  }
}

onMounted(() => {
  loadScholarships()
  if (!isAdmin.value) {
    loadMyApplications()
  }
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
  font-size: 16px;
}
</style>
