<template>
  <div class="checkin-page">
    <el-row :gutter="20">
      <el-col :span="16">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">报到记录</span>
              <div style="display:flex;gap:8px">
                <el-button type="primary" @click="showManualDialog"><el-icon><Plus /></el-icon> 手动报到</el-button>
                <el-button type="success" @click="showQrcodeDialog"><el-icon><Connection /></el-icon> 报到二维码</el-button>
                <el-button type="danger" :disabled="!selectedRows.length" @click="batchDelete"><el-icon><Delete /></el-icon> 批量删除</el-button>
              </div>
            </div>
          </template>

          <div style="margin-bottom:16px;display:flex;gap:12px">
            <el-input v-model="keyword" placeholder="搜索姓名/工号/科室" clearable style="width:250px" @clear="loadRecords">
              <template #append><el-button @click="loadRecords"><el-icon><Search /></el-icon></el-button></template>
            </el-input>
          </div>

          <el-table :data="records" border stripe @selection-change="handleSelectionChange">
            <el-table-column type="selection" width="50" />
            <el-table-column prop="real_name" label="姓名" width="100" />
            <el-table-column prop="employee_no" label="工号" width="120" />
            <el-table-column prop="department" label="科室" width="160" />
            <el-table-column prop="checkin_time" label="报到时间" width="170">
              <template #default="{ row }">{{ row.checkin_time?.substring(0, 16) }}</template>
            </el-table-column>
            <el-table-column prop="checkin_method" label="报到方式" width="100">
              <template #default="{ row }">{{ row.checkin_method === 'qrcode' ? '扫码' : '手动' }}</template>
            </el-table-column>
            <el-table-column prop="status" label="状态" width="100">
              <template #default="{ row }">
                <el-tag :type="row.status === 'checked_in' ? 'success' : 'info'">{{ row.status === 'checked_in' ? '已报到' : '已取消' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="100" fixed="right">
              <template #default="{ row }">
                <el-button size="small" type="danger" @click="deleteRecord(row.id)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>

          <el-pagination style="margin-top:16px;justify-content:flex-end" v-model:current-page="page" v-model:page-size="pageSize" :total="total" layout="total, prev, pager, next" @change="loadRecords" />
        </el-card>
      </el-col>

      <el-col :span="8">
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header><span style="font-weight:600">科室报到统计</span></template>
          <div v-if="summary.departments?.length">
            <div v-for="d in summary.departments" :key="d.department" style="display:flex;justify-content:space-between;padding:8px 0;border-bottom:1px solid #f0f0f0">
              <span>{{ d.department }}</span>
              <el-tag type="success">{{ d.checkin_count }}人已报到</el-tag>
            </div>
          </div>
          <el-empty v-else description="暂无数据" :image-size="60" />
          <div style="margin-top:12px;text-align:center;color:#909399;font-size:13px">
            在站: {{ summary.total_postdocs }} 人 | 已报到: {{ summary.total_checked_in }} 人
          </div>
        </el-card>

        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">报到须知</span>
              <el-button size="small" @click="showNoticeDialog"><el-icon><Plus /></el-icon></el-button>
            </div>
          </template>
          <div v-if="notices.length">
            <div v-for="n in notices" :key="n.id" style="margin-bottom:12px;padding:12px;background:#f5f7fa;border-radius:6px">
              <div style="display:flex;justify-content:space-between;align-items:center">
                <strong>{{ n.title }}</strong>
                <el-button size="small" type="danger" text @click="deleteNotice(n.id)">删除</el-button>
              </div>
              <p style="margin:8px 0 0;white-space:pre-line;color:#606266;font-size:13px">{{ n.content }}</p>
            </div>
          </div>
          <el-empty v-else description="暂无须知" :image-size="60" />
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="manualVisible" title="手动报到" width="500px">
      <el-form :model="manualForm" label-width="80px">
        <el-form-item label="博士后">
          <el-select v-model="manualForm.user_id" filterable placeholder="选择博士后" style="width:100%" @change="onPostdocSelect">
            <el-option v-for="p in postdocList" :key="p.id" :label="`${p.real_name} (${p.employee_no || '无工号'})`" :value="p.user_id" />
          </el-select>
        </el-form-item>
        <el-form-item label="工号"><el-input v-model="manualForm.employee_no" /></el-form-item>
        <el-form-item label="姓名"><el-input v-model="manualForm.real_name" /></el-form-item>
        <el-form-item label="科室"><el-input v-model="manualForm.department" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="manualVisible = false">取消</el-button>
        <el-button type="primary" @click="submitManual">确认报到</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="qrcodeVisible" title="报到二维码" width="400px">
      <div style="text-align:center;padding:20px">
        <div style="width:200px;height:200px;margin:0 auto;background:#f5f7fa;border:2px dashed #dcdfe6;display:flex;align-items:center;justify-content:center;border-radius:8px">
          <span style="color:#909399">二维码区域</span>
        </div>
        <p style="margin-top:16px;color:#606266">请博士后使用手机扫描二维码完成报到</p>
        <el-button type="primary" style="margin-top:12px" @click="qrcodeVisible = false">关闭</el-button>
      </div>
    </el-dialog>

    <el-dialog v-model="noticeDialogVisible" title="添加报到须知" width="500px">
      <el-form :model="noticeForm" label-width="80px">
        <el-form-item label="标题"><el-input v-model="noticeForm.title" /></el-form-item>
        <el-form-item label="内容"><el-input v-model="noticeForm.content" type="textarea" :rows="6" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="noticeDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitNotice">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getCheckinRecords, getDepartmentSummary, manualCheckin, batchDeleteCheckin, deleteCheckin, getCheckinNotices, createCheckinNotice, deleteCheckinNotice } from '../api/checkin'
import { getPostdocList } from '../api/statistics'

const records = ref([])
const page = ref(1)
const pageSize = ref(10)
const total = ref(0)
const keyword = ref('')
const selectedRows = ref([])
const summary = ref({})

const manualVisible = ref(false)
const manualForm = ref({})
const postdocList = ref([])

const qrcodeVisible = ref(false)

const notices = ref([])
const noticeDialogVisible = ref(false)
const noticeForm = ref({ title: '', content: '' })

const loadRecords = async () => {
  try {
    const params = { page: page.value, page_size: pageSize.value }
    if (keyword.value) params.keyword = keyword.value
    const res = await getCheckinRecords(params)
    records.value = res.items || []
    total.value = res.total || 0
  } catch {}
}

const loadSummary = async () => {
  try { summary.value = await getDepartmentSummary() } catch {}
}

const loadNotices = async () => {
  try { notices.value = await getCheckinNotices() } catch {}
}

const loadPostdocList = async () => {
  try {
    const res = await getPostdocList({ page_size: 100 })
    postdocList.value = res.items || []
  } catch {}
}

const handleSelectionChange = (rows) => { selectedRows.value = rows }

const showManualDialog = () => { manualForm.value = { checkin_method: 'manual' }; manualVisible.value = true }

const onPostdocSelect = (uid) => {
  const p = postdocList.value.find(x => x.user_id === uid)
  if (p) {
    manualForm.value.employee_no = p.employee_no
    manualForm.value.real_name = p.real_name
    manualForm.value.department = p.department
  }
}

const submitManual = async () => {
  try {
    await manualCheckin(manualForm.value)
    ElMessage.success('报到成功'); manualVisible.value = false; loadRecords(); loadSummary()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '报到失败') }
}

const showQrcodeDialog = () => { qrcodeVisible.value = true }

const batchDelete = async () => {
  await ElMessageBox.confirm(`确定删除${selectedRows.value.length}条记录?`, '确认', { type: 'warning' })
  try {
    await batchDeleteCheckin({ ids: selectedRows.value.map(r => r.id) })
    ElMessage.success('删除成功'); loadRecords(); loadSummary()
  } catch {}
}

const deleteRecord = async (id) => {
  await ElMessageBox.confirm('确定删除?', '确认', { type: 'warning' })
  try { await deleteCheckin(id); ElMessage.success('删除成功'); loadRecords(); loadSummary() } catch {}
}

const showNoticeDialog = () => { noticeForm.value = { title: '', content: '' }; noticeDialogVisible.value = true }

const submitNotice = async () => {
  try {
    await createCheckinNotice(noticeForm.value)
    ElMessage.success('添加成功'); noticeDialogVisible.value = false; loadNotices()
  } catch (e) { ElMessage.error('添加失败') }
}

const deleteNotice = async (id) => {
  await ElMessageBox.confirm('确定删除该须知?', '确认', { type: 'warning' })
  try { await deleteCheckinNotice(id); ElMessage.success('删除成功'); loadNotices() } catch {}
}

onMounted(() => { loadRecords(); loadSummary(); loadNotices(); loadPostdocList() })
</script>

<style scoped>
.checkin-page { border-radius: 8px; }
</style>
