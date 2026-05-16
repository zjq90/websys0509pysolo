<template>
  <div class="warning-content-settings-page">
    <el-card>
      <template #header>
        <span>预警内容设置</span>
      </template>

      <el-table :data="settings" style="width: 100%" v-loading="loading">
        <el-table-column prop="setting_key" label="配置键" width="150" />
        <el-table-column prop="setting_name" label="配置名称" width="150" />
        <el-table-column prop="description" label="描述" />
        <el-table-column label="自动功能配置">
          <template #default="{ row }">
            <div class="flag-list">
              <el-tag v-if="row.is_auto_feedback_progress" type="primary">自动反馈进度</el-tag>
              <el-tag v-if="row.is_auto_remind_graduation" type="success">提醒毕业</el-tag>
              <el-tag v-if="row.is_auto_remind_thesis" type="warning">提醒论文</el-tag>
              <el-tag v-if="row.is_auto_remind_training_plan" type="info">提醒培养计划</el-tag>
              <el-tag v-if="row.is_auto_check_training_plan" type="danger">检查培养计划</el-tag>
              <el-tag v-if="row.is_auto_check_courses" type="warning">检查课程</el-tag>
              <el-tag v-if="row.is_auto_check_study_period" type="success">检查学习期限</el-tag>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="remind_days_before" label="提前提醒天数" width="120" />
        <el-table-column prop="check_frequency" label="检查频率" width="120" />
        <el-table-column prop="is_enabled" label="状态" width="100">
          <template #default="{ row }">
            <el-switch v-model="row.is_enabled" @change="updateSetting(row)" />
          </template>
        </el-table-column>
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="handleEdit(row)">编辑</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="showEditDialog" title="编辑预警内容设置" width="600px">
      <el-form ref="settingForm" :model="settingForm" label-width="180px">
        <el-form-item label="配置键">
          <el-input v-model="settingForm.setting_key" disabled />
        </el-form-item>
        <el-form-item label="配置名称">
          <el-input v-model="settingForm.setting_name" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="settingForm.description" type="textarea" :rows="2" />
        </el-form-item>
        <el-divider content-position="left">自动功能开关</el-divider>
        <el-form-item label="自动反馈进度">
          <el-switch v-model="settingForm.is_auto_feedback_progress" />
        </el-form-item>
        <el-form-item label="自动提醒毕业">
          <el-switch v-model="settingForm.is_auto_remind_graduation" />
        </el-form-item>
        <el-form-item label="自动提醒论文">
          <el-switch v-model="settingForm.is_auto_remind_thesis" />
        </el-form-item>
        <el-form-item label="自动提醒培养计划">
          <el-switch v-model="settingForm.is_auto_remind_training_plan" />
        </el-form-item>
        <el-form-item label="自动检查培养计划">
          <el-switch v-model="settingForm.is_auto_check_training_plan" />
        </el-form-item>
        <el-form-item label="自动检查课程">
          <el-switch v-model="settingForm.is_auto_check_courses" />
        </el-form-item>
        <el-form-item label="自动检查学习期限">
          <el-switch v-model="settingForm.is_auto_check_study_period" />
        </el-form-item>
        <el-divider content-position="left">其他配置</el-divider>
        <el-form-item label="提前提醒天数">
          <el-input-number v-model="settingForm.remind_days_before" :min="1" :max="365" />
        </el-form-item>
        <el-form-item label="检查频率">
          <el-select v-model="settingForm.check_frequency">
            <el-option label="每天" value="daily" />
            <el-option label="每周" value="weekly" />
            <el-option label="每月" value="monthly" />
          </el-select>
        </el-form-item>
        <el-form-item label="是否启用">
          <el-switch v-model="settingForm.is_enabled" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showEditDialog = false">取消</el-button>
        <el-button type="primary" @click="saveSetting">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/utils/request'

const settings = ref([])
const loading = ref(false)
const showEditDialog = ref(false)
const editingId = ref(null)

const settingForm = ref({
  setting_key: '',
  setting_name: '',
  description: '',
  is_auto_feedback_progress: false,
  is_auto_remind_graduation: false,
  is_auto_remind_thesis: false,
  is_auto_remind_training_plan: false,
  is_auto_check_training_plan: false,
  is_auto_check_courses: false,
  is_auto_check_study_period: false,
  remind_days_before: 30,
  check_frequency: 'daily',
  is_enabled: true
})

const loadSettings = async () => {
  loading.value = true
  try {
    settings.value = await request({
      url: '/warning/content-settings',
      method: 'get'
    })
  } catch (error) {
    console.error('加载配置失败:', error)
  } finally {
    loading.value = false
  }
}

const updateSetting = async (row) => {
  try {
    await request({
      url: `/warning/content-settings/${row.id}`,
      method: 'put',
      data: row
    })
    ElMessage.success('更新成功')
  } catch (error) {
    console.error('更新失败:', error)
    row.is_enabled = !row.is_enabled
  }
}

const handleEdit = (row) => {
  editingId.value = row.id
  settingForm.value = { ...row }
  showEditDialog.value = true
}

const saveSetting = async () => {
  try {
    await request({
      url: `/warning/content-settings/${editingId.value}`,
      method: 'put',
      data: settingForm.value
    })
    ElMessage.success('保存成功')
    showEditDialog.value = false
    loadSettings()
  } catch (error) {
    console.error('保存失败:', error)
  }
}

onMounted(() => {
  loadSettings()
})
</script>

<style scoped>
.flag-list {
  display: flex;
  flex-wrap: wrap;
  gap: 5px;
}
</style>
