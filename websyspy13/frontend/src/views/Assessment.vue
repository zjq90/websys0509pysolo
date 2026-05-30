<template>
  <div class="assessment-page">
    <el-tabs v-model="activeTab" type="border-card">
      <el-tab-pane label="考核设置" name="settings" v-if="user.role === 'admin'">
        <div style="margin-bottom:16px">
          <el-button type="primary" @click="showSettingDialog"><el-icon><Plus /></el-icon> 添加考核设置</el-button>
        </div>
        <el-table :data="settings" border stripe>
          <el-table-column prop="assessment_type" label="考核类型" width="120">
            <template #default="{ row }">{{ {opening:'开题',midterm:'中期考核',exit:'出站考核'}[row.assessment_type] }}</template>
          </el-table-column>
          <el-table-column prop="department" label="适用科室" width="150">
            <template #default="{ row }">{{ row.department || '全部科室' }}</template>
          </el-table-column>
          <el-table-column prop="preset_date" label="预设开始日期" width="130" />
          <el-table-column prop="duration_days" label="持续天数" width="100" />
          <el-table-column prop="reminder_days_before" label="提前提醒天数" width="120" />
          <el-table-column prop="is_active" label="状态" width="80">
            <template #default="{ row }"><el-tag :type="row.is_active?'success':'info'">{{ row.is_active?'启用':'禁用' }}</el-tag></template>
          </el-table-column>
          <el-table-column label="操作" width="150" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="editSetting(row)">编辑</el-button>
              <el-button size="small" type="danger" @click="handleDeleteSetting(row.id)">删除</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>

      <el-tab-pane label="考核记录" name="records">
        <div style="margin-bottom:16px;display:flex;gap:12px">
          <el-select v-model="recordFilters.assessment_type" placeholder="考核类型" clearable style="width:150px" @change="loadRecords">
            <el-option label="开题" value="opening" /><el-option label="中期考核" value="midterm" /><el-option label="出站考核" value="exit" />
          </el-select>
          <el-select v-model="recordFilters.status" placeholder="状态" clearable style="width:150px" @change="loadRecords">
            <el-option label="已提交" value="submitted" /><el-option label="评审中" value="under_review" />
            <el-option label="已通过" value="passed" /><el-option label="未通过" value="failed" />
          </el-select>
          <el-button type="primary" v-if="user.role === 'postdoc'" @click="showRecordDialog"><el-icon><Plus /></el-icon> 提交考核资料</el-button>
        </div>

        <el-table :data="records" border stripe>
          <el-table-column prop="real_name" label="姓名" width="100" />
          <el-table-column prop="assessment_type" label="考核类型" width="120">
            <template #default="{ row }">{{ {opening:'开题',midterm:'中期考核',exit:'出站考核'}[row.assessment_type] }}</template>
          </el-table-column>
          <el-table-column prop="title" label="报告标题" show-overflow-tooltip />
          <el-table-column prop="submit_date" label="提交日期" width="120" />
          <el-table-column prop="status" label="状态" width="100">
            <template #default="{ row }">
              <el-tag :type="{submitted:'info',under_review:'warning',passed:'success',failed:'danger'}[row.status]">
                {{ {submitted:'已提交',under_review:'评审中',passed:'已通过',failed:'未通过'}[row.status] }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="score" label="评分" width="80" />
          <el-table-column prop="comment" label="评审意见" show-overflow-tooltip />
          <el-table-column label="操作" width="200" fixed="right">
            <template #default="{ row }">
              <el-button size="small" @click="viewRecord(row)">查看</el-button>
              <template v-if="user.role === 'admin'">
                <el-button size="small" type="success" @click="reviewRecord(row, 'passed')">通过</el-button>
                <el-button size="small" type="danger" @click="reviewRecord(row, 'failed')">不通过</el-button>
              </template>
            </template>
          </el-table-column>
        </el-table>

        <el-pagination style="margin-top:16px;justify-content:flex-end" v-model:current-page="recordPage" v-model:page-size="recordPageSize" :total="recordTotal" layout="total, prev, pager, next" @change="loadRecords" />
      </el-tab-pane>
    </el-tabs>

    <el-dialog v-model="settingDialogVisible" :title="editingSettingId ? '编辑考核设置' : '添加考核设置'" width="500px">
      <el-form :model="settingForm" label-width="120px">
        <el-form-item label="考核类型">
          <el-select v-model="settingForm.assessment_type" style="width:100%">
            <el-option label="开题" value="opening" /><el-option label="中期考核" value="midterm" /><el-option label="出站考核" value="exit" />
          </el-select>
        </el-form-item>
        <el-form-item label="适用科室"><el-input v-model="settingForm.department" placeholder="留空表示全部科室" /></el-form-item>
        <el-form-item label="预设开始日期"><el-date-picker v-model="settingForm.preset_date" type="date" value-format="YYYY-MM-DD" style="width:100%" /></el-form-item>
        <el-form-item label="持续天数"><el-input-number v-model="settingForm.duration_days" :min="1" :max="365" /></el-form-item>
        <el-form-item label="提前提醒天数"><el-input-number v-model="settingForm.reminder_days_before" :min="0" :max="30" /></el-form-item>
        <el-form-item label="是否启用"><el-switch v-model="settingForm.is_active" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="settingDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveSetting">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="recordDialogVisible" title="提交考核资料" width="600px">
      <el-form :model="recordForm" label-width="100px">
        <el-form-item label="考核类型" required>
          <el-select v-model="recordForm.assessment_type" style="width:100%">
            <el-option label="开题" value="opening" /><el-option label="中期考核" value="midterm" /><el-option label="出站考核" value="exit" />
          </el-select>
        </el-form-item>
        <el-form-item label="报告标题"><el-input v-model="recordForm.title" /></el-form-item>
        <el-form-item label="内容摘要"><el-input v-model="recordForm.content" type="textarea" :rows="4" /></el-form-item>
        <el-form-item label="上传材料">
          <el-upload :action="'/api/upload/'" :on-success="handleUploadSuccess" :multiple="true">
            <el-button type="primary"><el-icon><Upload /></el-icon> 选择文件</el-button>
          </el-upload>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="recordDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitRecord">提交</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="detailVisible" title="考核详情" width="600px">
      <el-descriptions :column="2" border v-if="currentRecord">
        <el-descriptions-item label="姓名">{{ currentRecord.real_name }}</el-descriptions-item>
        <el-descriptions-item label="考核类型">{{ {opening:'开题',midterm:'中期考核',exit:'出站考核'}[currentRecord.assessment_type] }}</el-descriptions-item>
        <el-descriptions-item label="报告标题" :span="2">{{ currentRecord.title }}</el-descriptions-item>
        <el-descriptions-item label="内容摘要" :span="2">{{ currentRecord.content }}</el-descriptions-item>
        <el-descriptions-item label="评分">{{ currentRecord.score || '-' }}</el-descriptions-item>
        <el-descriptions-item label="状态">{{ {submitted:'已提交',under_review:'评审中',passed:'已通过',failed:'未通过'}[currentRecord.status] }}</el-descriptions-item>
        <el-descriptions-item label="评审意见" :span="2">{{ currentRecord.comment || '暂无' }}</el-descriptions-item>
      </el-descriptions>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAssessmentSettings, createAssessmentSetting, updateAssessmentSetting, deleteAssessmentSetting, getAssessmentRecords, createAssessmentRecord, reviewAssessmentRecord } from '../api/assessment'

const user = computed(() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })

const activeTab = ref(user.value.role === 'admin' ? 'settings' : 'records')
const settings = ref([])
const settingDialogVisible = ref(false)
const settingForm = ref({})
const editingSettingId = ref(null)

const records = ref([])
const recordPage = ref(1)
const recordPageSize = ref(10)
const recordTotal = ref(0)
const recordFilters = ref({ assessment_type: '', status: '' })
const recordDialogVisible = ref(false)
const recordForm = ref({})
const detailVisible = ref(false)
const currentRecord = ref(null)

const loadSettings = async () => {
  try { settings.value = await getAssessmentSettings() } catch {}
}

const loadRecords = async () => {
  try {
    const params = { page: recordPage.value, page_size: recordPageSize.value }
    if (recordFilters.value.assessment_type) params.assessment_type = recordFilters.value.assessment_type
    if (recordFilters.value.status) params.status = recordFilters.value.status
    if (user.value.role === 'postdoc') params.user_id = user.value.id
    const res = await getAssessmentRecords(params)
    records.value = res.items || []
    recordTotal.value = res.total || 0
  } catch {}
}

const showSettingDialog = () => {
  settingForm.value = { assessment_type: 'opening', duration_days: 30, reminder_days_before: 7, is_active: true }
  editingSettingId.value = null; settingDialogVisible.value = true
}

const editSetting = (row) => {
  settingForm.value = { ...row }; editingSettingId.value = row.id; settingDialogVisible.value = true
}

const saveSetting = async () => {
  try {
    if (editingSettingId.value) await updateAssessmentSetting(editingSettingId.value, settingForm.value)
    else await createAssessmentSetting(settingForm.value)
    ElMessage.success('保存成功'); settingDialogVisible.value = false; loadSettings()
  } catch (e) { ElMessage.error('保存失败') }
}

const handleDeleteSetting = async (id) => {
  await ElMessageBox.confirm('确定删除?', '确认', { type: 'warning' })
  try { await deleteAssessmentSetting(id); ElMessage.success('删除成功'); loadSettings() } catch {}
}

const showRecordDialog = () => {
  recordForm.value = { assessment_type: 'opening' }; recordDialogVisible.value = true
}

const handleUploadSuccess = (res) => {
  if (!recordForm.value.materials) recordForm.value.materials = '[]'
  const arr = JSON.parse(recordForm.value.materials)
  arr.push(res.path)
  recordForm.value.materials = JSON.stringify(arr)
}

const submitRecord = async () => {
  try {
    recordForm.value.submit_date = new Date().toISOString().substring(0, 10)
    await createAssessmentRecord(recordForm.value, user.value.id)
    ElMessage.success('提交成功'); recordDialogVisible.value = false; loadRecords()
  } catch (e) { ElMessage.error(e.response?.data?.detail || '提交失败') }
}

const viewRecord = (row) => { currentRecord.value = row; detailVisible.value = true }

const reviewRecord = async (row, status) => {
  const { value: score } = await ElMessageBox.prompt('请输入评分（可选）', '评审', { inputPattern: /^$|^\d+(\.\d+)?$/, inputErrorMessage: '请输入数字' }).catch(() => ({ value: '' }))
  const { value: comment } = await ElMessageBox.prompt('请输入评审意见', '评审').catch(() => ({ value: '' }))

  try {
    await reviewAssessmentRecord(row.id, { status, score: score ? parseFloat(score) : undefined, comment, reviewer_id: user.value.id })
    ElMessage.success('评审成功'); loadRecords()
  } catch (e) { ElMessage.error('评审失败') }
}

onMounted(() => { loadSettings(); loadRecords() })
</script>

<style scoped>
.assessment-page { background: #fff; border-radius: 8px; padding: 20px; }
</style>
