<template>
  <div class="exit-check-page">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">出站条件设置</span>
              <el-button type="primary" size="small" v-if="user.role === 'admin'" @click="showReqDialog"><el-icon><Plus /></el-icon></el-button>
            </div>
          </template>
          <div v-if="requirements.length">
            <div v-for="req in requirements" :key="req.id" style="padding:12px;border:1px solid #ebeef5;border-radius:6px;margin-bottom:10px">
              <div style="display:flex;justify-content:space-between;align-items:center">
                <div>
                  <strong>{{ req.name }}</strong>
                  <el-tag size="small" style="margin-left:8px" :type="{paper:'danger',project:'warning',patent:'',assessment:'success',other:'info'}[req.requirement_type]">
                    {{ {paper:'论文',project:'项目',patent:'专利',assessment:'考核',other:'其他'}[req.requirement_type] || req.requirement_type }}
                  </el-tag>
                </div>
                <div v-if="user.role === 'admin'">
                  <el-button size="small" text @click="editReq(req)">编辑</el-button>
                  <el-button size="small" text type="danger" @click="deleteReq(req.id)">删除</el-button>
                </div>
              </div>
              <p style="margin:6px 0 0;color:#909399;font-size:13px">{{ req.description }}</p>
              <p style="margin:4px 0 0;color:#E6A23C;font-size:13px">最低要求: {{ req.min_count }} 项</p>
            </div>
          </div>
          <el-empty v-else description="暂无出站条件" :image-size="60" />
        </el-card>
      </el-col>

      <el-col :span="16">
        <el-card shadow="hover" style="margin-bottom:20px">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">出站条件达成情况</span>
              <el-button type="primary" @click="checkQualification"><el-icon><CircleCheck /></el-icon> 检查是否达到出站要求</el-button>
            </div>
          </template>

          <el-alert v-if="checkResult" :title="checkResult.message" :type="checkResult.qualified ? 'success' : 'warning'" show-icon style="margin-bottom:16px" />

          <el-table :data="exitRecords" border stripe>
            <el-table-column prop="requirement_name" label="条件名称" width="150" />
            <el-table-column prop="requirement_type" label="类型" width="80">
              <template #default="{ row }">
                <el-tag size="small" :type="{paper:'danger',project:'warning',patent:'',assessment:'success',other:'info'}[row.requirement_type]">
                  {{ {paper:'论文',project:'项目',patent:'专利',assessment:'考核',other:'其他'}[row.requirement_type] || row.requirement_type }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="min_count" label="最低要求" width="90">
              <template #default="{ row }">{{ row.min_count }} 项</template>
            </el-table-column>
            <el-table-column prop="completed_count" label="已完成" width="90">
              <template #default="{ row }">
                <el-input-number v-if="user.role === 'postdoc'" v-model="row.completed_count" :min="0" size="small" @change="updateRecord(row)" />
                <span v-else>{{ row.completed_count }} 项</span>
              </template>
            </el-table-column>
            <el-table-column prop="is_qualified" label="是否达标" width="90">
              <template #default="{ row }">
                <el-tag :type="row.is_qualified ? 'success' : 'danger'">{{ row.is_qualified ? '达标' : '未达标' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="remark" label="备注" show-overflow-tooltip />
            <el-table-column label="操作" width="120" v-if="user.role === 'postdoc'">
              <template #default="{ row }">
                <el-button size="small" @click="editRecord(row)">更新</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>

    <el-dialog v-model="reqDialogVisible" :title="editingReqId ? '编辑出站条件' : '添加出站条件'" width="500px">
      <el-form :model="reqForm" label-width="100px">
        <el-form-item label="条件名称"><el-input v-model="reqForm.name" /></el-form-item>
        <el-form-item label="条件类型">
          <el-select v-model="reqForm.requirement_type" style="width:100%">
            <el-option label="论文" value="paper" /><el-option label="项目" value="project" />
            <el-option label="专利" value="patent" /><el-option label="考核" value="assessment" />
            <el-option label="其他" value="other" />
          </el-select>
        </el-form-item>
        <el-form-item label="条件描述"><el-input v-model="reqForm.description" type="textarea" :rows="3" /></el-form-item>
        <el-form-item label="最少数量"><el-input-number v-model="reqForm.min_count" :min="1" /></el-form-item>
        <el-form-item label="启用"><el-switch v-model="reqForm.is_active" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="reqDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveReq">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getExitRequirements, createExitRequirement, updateExitRequirement, deleteExitRequirement, getExitRecords, createExitRecord, updateExitRecord, checkExitQualification } from '../api/exitRequirement'

const user = computed(() => { try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} } })

const requirements = ref([])
const exitRecords = ref([])
const checkResult = ref(null)

const reqDialogVisible = ref(false)
const reqForm = ref({})
const editingReqId = ref(null)

const loadRequirements = async () => {
  try { requirements.value = await getExitRequirements() } catch {}
}

const loadExitRecords = async () => {
  try { exitRecords.value = await getExitRecords(user.value.id) } catch {}
}

const checkQualification = async () => {
  try {
    checkResult.value = await checkExitQualification(user.value.id)
    await loadExitRecords()
  } catch {}
}

const showReqDialog = () => {
  reqForm.value = { requirement_type: 'paper', min_count: 1, is_active: true }
  editingReqId.value = null; reqDialogVisible.value = true
}

const editReq = (row) => { reqForm.value = { ...row }; editingReqId.value = row.id; reqDialogVisible.value = true }

const saveReq = async () => {
  try {
    if (editingReqId.value) await updateExitRequirement(editingReqId.value, reqForm.value)
    else await createExitRequirement(reqForm.value)
    ElMessage.success('保存成功'); reqDialogVisible.value = false; loadRequirements()
  } catch {}
}

const deleteReq = async (id) => {
  await ElMessageBox.confirm('确定删除?', '确认', { type: 'warning' })
  try { await deleteExitRequirement(id); ElMessage.success('删除成功'); loadRequirements() } catch {}
}

const updateRecord = async (row) => {
  try {
    await updateExitRecord(row.id, { completed_count: row.completed_count })
    const req = requirements.value.find(r => r.id === row.requirement_id)
    if (req) row.is_qualified = row.completed_count >= req.min_count
  } catch {}
}

const editRecord = async (row) => {
  try {
    await updateExitRecord(row.id, { completed_count: row.completed_count, remark: row.remark })
    ElMessage.success('更新成功'); loadExitRecords()
  } catch {}
}

onMounted(() => { loadRequirements(); if (user.value.role === 'postdoc') loadExitRecords() })
</script>

<style scoped>
.exit-check-page { border-radius: 8px; }
</style>
