<template>
  <div class="page-container">
    <div class="page-header">
      <h2>基础数据管理</h2>
    </div>

    <el-tabs v-model="activeTab">
      <el-tab-pane label="科室管理" name="department">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>科室列表</span>
              <el-button type="primary" size="small" @click="openDeptDialog">新增</el-button>
            </div>
          </template>
          <el-table :data="departments" stripe border>
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="name" label="科室名称" />
            <el-table-column prop="code" label="科室代码" />
            <el-table-column prop="description" label="描述" />
            <el-table-column prop="created_at" label="创建时间" width="180" />
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button type="primary" size="small" @click="editDept(row)">编辑</el-button>
                <el-button type="danger" size="small" @click="deleteDept(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-tab-pane>
      
      <el-tab-pane label="学科管理" name="discipline">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>学科列表</span>
              <el-button type="primary" size="small" @click="openDiscDialog">新增</el-button>
            </div>
          </template>
          <el-table :data="disciplines" stripe border>
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="name" label="学科名称" />
            <el-table-column prop="code" label="学科代码" />
            <el-table-column prop="description" label="描述" />
            <el-table-column prop="created_at" label="创建时间" width="180" />
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button type="primary" size="small" @click="editDisc(row)">编辑</el-button>
                <el-button type="danger" size="small" @click="deleteDisc(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-tab-pane>
      
      <el-tab-pane label="流动站管理" name="mobile_station">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>流动站列表</span>
              <el-button type="primary" size="small" @click="openStationDialog">新增</el-button>
            </div>
          </template>
          <el-table :data="mobileStations" stripe border>
            <el-table-column prop="id" label="ID" width="80" />
            <el-table-column prop="name" label="名称" />
            <el-table-column prop="code" label="代码" />
            <el-table-column prop="description" label="描述" />
            <el-table-column prop="created_at" label="创建时间" width="180" />
            <el-table-column label="操作" width="150">
              <template #default="{ row }">
                <el-button type="primary" size="small" @click="editStation(row)">编辑</el-button>
                <el-button type="danger" size="small" @click="deleteStation(row)">删除</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-tab-pane>
    </el-tabs>

    <el-dialog v-model="deptDialogVisible" title="科室信息" width="500px">
      <el-form :model="deptForm" label-width="80px">
        <el-form-item label="科室名称">
          <el-input v-model="deptForm.name" placeholder="请输入科室名称" />
        </el-form-item>
        <el-form-item label="科室代码">
          <el-input v-model="deptForm.code" placeholder="请输入科室代码" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="deptForm.description" type="textarea" :rows="3" placeholder="请输入描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="deptDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveDept">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="discDialogVisible" title="学科信息" width="500px">
      <el-form :model="discForm" label-width="80px">
        <el-form-item label="学科名称">
          <el-input v-model="discForm.name" placeholder="请输入学科名称" />
        </el-form-item>
        <el-form-item label="学科代码">
          <el-input v-model="discForm.code" placeholder="请输入学科代码" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="discForm.description" type="textarea" :rows="3" placeholder="请输入描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="discDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveDisc">保存</el-button>
      </template>
    </el-dialog>

    <el-dialog v-model="stationDialogVisible" title="流动站信息" width="500px">
      <el-form :model="stationForm" label-width="80px">
        <el-form-item label="流动站名称">
          <el-input v-model="stationForm.name" placeholder="请输入流动站名称" />
        </el-form-item>
        <el-form-item label="代码">
          <el-input v-model="stationForm.code" placeholder="请输入代码" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="stationForm.description" type="textarea" :rows="3" placeholder="请输入描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="stationDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveStation">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const activeTab = ref('department')

const departments = ref([])
const disciplines = ref([])
const mobileStations = ref([])

const deptDialogVisible = ref(false)
const discDialogVisible = ref(false)
const stationDialogVisible = ref(false)

const deptForm = ref({ id: null, name: '', code: '', description: '' })
const discForm = ref({ id: null, name: '', code: '', description: '' })
const stationForm = ref({ id: null, name: '', code: '', description: '' })

let editingDeptId = null
let editingDiscId = null
let editingStationId = null

const loadData = () => {
  loadDepartments()
  loadDisciplines()
  loadMobileStations()
}

const loadDepartments = () => {
  departments.value = [
    { id: 1, name: '计算机科学与技术系', code: 'CS', description: '计算机科学与技术系', created_at: '2024-01-01' },
    { id: 2, name: '电子工程系', code: 'EE', description: '电子工程系', created_at: '2024-01-01' }
  ]
}

const loadDisciplines = () => {
  disciplines.value = [
    { id: 1, name: '计算机科学与技术', code: '0812', description: '计算机科学与技术', created_at: '2024-01-01' },
    { id: 2, name: '软件工程', code: '0835', description: '软件工程', created_at: '2024-01-01' }
  ]
}

const loadMobileStations = () => {
  mobileStations.value = [
    { id: 1, name: '计算机科学与技术流动站', code: 'CS001', description: '计算机科学与技术流动站', created_at: '2024-01-01' }
  ]
}

const openDeptDialog = () => {
  editingDeptId = null
  deptForm.value = { id: null, name: '', code: '', description: '' }
  deptDialogVisible.value = true
}

const editDept = (row) => {
  editingDeptId = row.id
  deptForm.value = { ...row }
  deptDialogVisible.value = true
}

const saveDept = () => {
  ElMessage.success(editingDeptId ? '更新成功' : '创建成功')
  deptDialogVisible.value = false
  loadDepartments()
}

const deleteDept = async (row) => {
  try {
    await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
    ElMessage.success('删除成功')
    loadDepartments()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const openDiscDialog = () => {
  editingDiscId = null
  discForm.value = { id: null, name: '', code: '', description: '' }
  discDialogVisible.value = true
}

const editDisc = (row) => {
  editingDiscId = row.id
  discForm.value = { ...row }
  discDialogVisible.value = true
}

const saveDisc = () => {
  ElMessage.success(editingDiscId ? '更新成功' : '创建成功')
  discDialogVisible.value = false
  loadDisciplines()
}

const deleteDisc = async (row) => {
  try {
    await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
    ElMessage.success('删除成功')
    loadDisciplines()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const openStationDialog = () => {
  editingStationId = null
  stationForm.value = { id: null, name: '', code: '', description: '' }
  stationDialogVisible.value = true
}

const editStation = (row) => {
  editingStationId = row.id
  stationForm.value = { ...row }
  stationDialogVisible.value = true
}

const saveStation = () => {
  ElMessage.success(editingStationId ? '更新成功' : '创建成功')
  stationDialogVisible.value = false
  loadMobileStations()
}

const deleteStation = async (row) => {
  try {
    await ElMessageBox.confirm('确认删除？', '提示', { type: 'warning' })
    ElMessage.success('删除成功')
    loadMobileStations()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
