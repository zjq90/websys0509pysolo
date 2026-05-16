<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">学科管理</span>
      <el-button type="primary" @click="openDialog">新增学科</el-button>
    </div>
    
    <el-table :data="disciplines" border style="width: 100%">
      <el-table-column prop="code" label="学科代码" width="120" />
      <el-table-column prop="name" label="学科名称" width="200" />
      <el-table-column prop="type" label="类型" width="120">
        <template #default="{ row }">
          <el-tag :type="row.type === '学术学科' ? 'primary' : 'success'">{{ row.type }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="level" label="级别" width="150" />
      <el-table-column prop="college" label="所属学院" width="150" />
      <el-table-column prop="is_key" label="重点学科" width="100">
        <template #default="{ row }">
          <el-tag v-if="row.is_key" type="danger">是</el-tag>
          <span v-else>-</span>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200" fixed="right">
        <template #default="{ row }">
          <el-button size="small" @click="openDialog(row)">编辑</el-button>
          <el-button size="small" type="danger" @click="handleDelete(row.id)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="isEdit ? '编辑学科' : '新增学科'" width="500px">
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="学科代码" prop="code">
          <el-input v-model="form.code" />
        </el-form-item>
        <el-form-item label="学科名称" prop="name">
          <el-input v-model="form.name" />
        </el-form-item>
        <el-form-item label="类型" prop="type">
          <el-select v-model="form.type" style="width: 100%">
            <el-option label="学术学科" value="学术学科" />
            <el-option label="专业学位" value="专业学位" />
          </el-select>
        </el-form-item>
        <el-form-item label="级别" prop="level">
          <el-select v-model="form.level" style="width: 100%">
            <el-option label="一级学科" value="一级学科" />
            <el-option label="二级学科" value="二级学科" />
            <el-option label="专业学位类别" value="专业学位类别" />
          </el-select>
        </el-form-item>
        <el-form-item label="所属学院" prop="college">
          <el-input v-model="form.college" />
        </el-form-item>
        <el-form-item label="是否重点学科">
          <el-switch v-model="form.is_key" />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="form.description" type="textarea" :rows="3" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { disciplineAPI } from '@/api'

const disciplines = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const loading = ref(false)
const formRef = ref(null)

const form = reactive({
  id: null,
  code: '',
  name: '',
  type: '学术学科',
  level: '',
  college: '',
  is_key: false,
  description: ''
})

const rules = {
  code: [{ required: true, message: '请输入学科代码', trigger: 'blur' }],
  name: [{ required: true, message: '请输入学科名称', trigger: 'blur' }],
  type: [{ required: true, message: '请选择类型', trigger: 'change' }]
}

const loadDisciplines = async () => {
  try {
    const res = await disciplineAPI.getAll()
    disciplines.value = res.data
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const openDialog = (row = null) => {
  isEdit.value = !!row
  if (row) {
    Object.assign(form, row)
  } else {
    Object.assign(form, {
      id: null, code: '', name: '', type: '学术学科', level: '', college: '', is_key: false, description: ''
    })
  }
  dialogVisible.value = true
}

const handleSubmit = async () => {
  await formRef.value.validate()
  loading.value = true
  try {
    if (isEdit.value) {
      await disciplineAPI.update(form.id, form)
      ElMessage.success('更新成功')
    } else {
      await disciplineAPI.create(form)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    loadDisciplines()
  } catch (error) {
    ElMessage.error(error.response?.data?.detail || '操作失败')
  } finally {
    loading.value = false
  }
}

const handleDelete = async (id) => {
  try {
    await ElMessageBox.confirm('确定要删除该学科吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    await disciplineAPI.delete(id)
    ElMessage.success('删除成功')
    loadDisciplines()
  } catch {}
}

onMounted(() => {
  loadDisciplines()
})
</script>
