<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">成果管理</div>
      <el-button v-if="isPostdoc" type="primary" @click="goToCreate">
        <el-icon><Plus /></el-icon>
        添加成果
      </el-button>
    </div>
    
    <div class="card">
      <div class="search-bar">
        <el-select
          v-model="searchParams.achievement_type_id"
          placeholder="成果类型"
          clearable
          style="width: 180px"
        >
          <el-option
            v-for="type in achievementTypes"
            :key="type.id"
            :label="type.name"
            :value="type.id"
          />
        </el-select>
        
        <el-select
          v-model="searchParams.status"
          placeholder="审批状态"
          clearable
          style="width: 180px"
        >
          <el-option label="待审批" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="已拒绝" value="rejected" />
        </el-select>
        
        <el-button type="primary" @click="loadData">
          <el-icon><Search /></el-icon>
          搜索
        </el-button>
        
        <el-button @click="resetSearch">
          <el-icon><Refresh /></el-icon>
          重置
        </el-button>
      </div>
      
      <el-table :data="tableData" v-loading="loading" stripe>
        <el-table-column prop="title" label="成果名称" min-width="200" />
        <el-table-column prop="achievement_type.name" label="类型" width="140" />
        <el-table-column v-if="isAdmin" prop="owner.full_name" label="申请人" width="120" />
        <el-table-column v-if="isAdmin" prop="owner.department" label="科室" width="160" />
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <span :class="['status-tag', `status-${row.status}`]">
              {{ statusText[row.status] }}
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="application_time" label="申请时间" width="160">
          <template #default="{ row }">
            {{ formatDate(row.application_time) }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" link @click="viewDetail(row)">查看</el-button>
            <el-button
              v-if="isPostdoc && row.is_editable"
              type="primary"
              link
              @click="editAchievement(row)"
            >
              编辑
            </el-button>
            <el-button
              v-if="isPostdoc && row.status === 'pending'"
              type="success"
              link
              @click="submitApproval(row)"
            >
              提交审批
            </el-button>
            <el-button
              v-if="isAdmin && row.status === 'pending'"
              type="success"
              link
              @click="approveAchievement(row)"
            >
              审批
            </el-button>
            <el-button
              v-if="(isPostdoc && row.is_editable) || isAdmin"
              type="danger"
              link
              @click="deleteAchievement(row)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <div class="pagination">
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.pageSize"
          :total="pagination.total"
          :page-sizes="[10, 20, 50, 100]"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handleCurrentChange"
        />
      </div>
    </div>
    
    <el-dialog
      v-model="approvalDialogVisible"
      title="成果审批"
      width="500px"
    >
      <el-form :model="approvalForm" label-width="80px">
        <el-form-item label="审批结果">
          <el-radio-group v-model="approvalForm.status">
            <el-radio value="approved">通过</el-radio>
            <el-radio value="rejected">拒绝</el-radio>
          </el-radio-group>
        </el-form-item>
        <el-form-item label="审批意见">
          <el-input
            v-model="approvalForm.comment"
            type="textarea"
            :rows="4"
            placeholder="请输入审批意见"
          />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="approvalDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="confirmApproval" :loading="approvalLoading">
          确认
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import dayjs from 'dayjs'
import { useUserStore } from '@/stores/user'
import { achievementApi } from '@/api'

const router = useRouter()
const userStore = useUserStore()

const isAdmin = computed(() => userStore.isAdmin)
const isPostdoc = computed(() => userStore.isPostdoc)

const loading = ref(false)
const approvalLoading = ref(false)
const approvalDialogVisible = ref(false)
const currentAchievement = ref(null)

const tableData = ref([])
const achievementTypes = ref([])

const searchParams = reactive({
  achievement_type_id: null,
  status: ''
})

const pagination = reactive({
  page: 1,
  pageSize: 10,
  total: 0
})

const approvalForm = reactive({
  status: 'approved',
  comment: ''
})

const statusText = {
  pending: '待审批',
  approved: '已通过',
  rejected: '已拒绝'
}

const formatDate = (date) => {
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

async function loadAchievementTypes() {
  try {
    achievementTypes.value = await achievementApi.getTypes()
  } catch (error) {
    console.error('Load types error:', error)
  }
}

async function loadData() {
  loading.value = true
  try {
    const params = {
      ...searchParams,
      skip: (pagination.page - 1) * pagination.pageSize,
      limit: pagination.pageSize
    }
    tableData.value = await achievementApi.getList(params)
  } catch (error) {
    console.error('Load data error:', error)
  } finally {
    loading.value = false
  }
}

function resetSearch() {
  searchParams.achievement_type_id = null
  searchParams.status = ''
  pagination.page = 1
  loadData()
}

function handleSizeChange(size) {
  pagination.pageSize = size
  pagination.page = 1
  loadData()
}

function handleCurrentChange(page) {
  pagination.page = page
  loadData()
}

function goToCreate() {
  router.push('/achievements/create')
}

function editAchievement(row) {
  router.push(`/achievements/edit/${row.id}`)
}

function viewDetail(row) {
  router.push(`/achievements/detail/${row.id}`)
}

async function submitApproval(row) {
  try {
    await ElMessageBox.confirm(
      '确定要提交该成果进行审批吗？提交后将无法修改。',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await achievementApi.submit(row.id)
    ElMessage.success('提交成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('Submit error:', error)
    }
  }
}

function approveAchievement(row) {
  currentAchievement.value = row
  approvalForm.status = 'approved'
  approvalForm.comment = ''
  approvalDialogVisible.value = true
}

async function confirmApproval() {
  if (!currentAchievement.value) return
  
  approvalLoading.value = true
  try {
    await achievementApi.approve(currentAchievement.value.id, approvalForm)
    ElMessage.success('审批成功')
    approvalDialogVisible.value = false
    loadData()
  } catch (error) {
    console.error('Approval error:', error)
  } finally {
    approvalLoading.value = false
  }
}

async function deleteAchievement(row) {
  try {
    await ElMessageBox.confirm(
      '确定要删除该成果吗？此操作不可恢复。',
      '提示',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }
    )
    await achievementApi.delete(row.id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      console.error('Delete error:', error)
    }
  }
}

onMounted(() => {
  loadAchievementTypes()
  loadData()
})
</script>

<style scoped lang="scss">
.pagination {
  margin-top: 20px;
  display: flex;
  justify-content: flex-end;
}
</style>
