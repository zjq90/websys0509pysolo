
<template>
  <div class="student-export">
    <el-card>
      <template #header>
        <span>批量导出学生</span>
      </template>
      
      <el-form :model="exportForm" label-width="120px">
        <el-form-item label="导出字段">
          <el-checkbox-group v-model="exportForm.fields">
            <el-row>
              <el-col :span="6" v-for="field in availableFields" :key="field.value">
                <el-checkbox :label="field.value">{{ field.label }}</el-checkbox>
              </el-col>
            </el-row>
          </el-checkbox-group>
        </el-form-item>
        
        <el-form-item label="筛选条件">
          <el-select v-model="exportForm.student_type" placeholder="学生类型" clearable style="width: 200px; margin-right: 10px">
            <el-option label="硕士" value="硕士" />
            <el-option label="博士" value="博士" />
            <el-option label="同等学力" value="同等学力" />
          </el-select>
          <el-select v-model="exportForm.status" placeholder="状态" clearable style="width: 200px">
            <el-option label="在读" value="在读" />
            <el-option label="休学" value="休学" />
            <el-option label="毕业" value="毕业" />
          </el-select>
        </el-form-item>
        
        <el-form-item>
          <el-button type="primary" @click="handleExport" :loading="loading">
            <el-icon><Download /></el-icon>
            导出数据
          </el-button>
          <el-button @click="selectAll">全选字段</el-button>
          <el-button @click="clearSelect">清空选择</el-button>
        </el-form-item>
      </el-form>
      
      <el-divider />
      
      <h4 style="margin-bottom: 15px">导出历史</h4>
      <el-table :data="exportHistory" border stripe>
        <el-table-column prop="created_at" label="导出时间" width="180" />
        <el-table-column prop="file_name" label="文件名" />
        <el-table-column prop="total_count" label="导出数量" width="120" />
        <el-table-column label="操作" width="100">
          <template #default="{ row }">
            <el-button type="primary" link size="small" @click="downloadFile(row.file_name)">下载</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElMessage } from 'element-plus'
import { exportStudents, downloadExportFile } from '@/api/students'

const loading = ref(false)

const availableFields = [
  { label: '学号', value: 'student_id' },
  { label: '姓名', value: 'name' },
  { label: '性别', value: 'gender' },
  { label: '出生日期', value: 'birthday' },
  { label: '身份证号', value: 'id_card' },
  { label: '院系', value: 'department_name' },
  { label: '专业', value: 'major' },
  { label: '学生类型', value: 'student_type' },
  { label: '学位', value: 'degree' },
  { label: '学历', value: 'education_level' },
  { label: '状态', value: 'status' },
  { label: '导师', value: 'tutor' },
  { label: '电话', value: 'phone' },
  { label: '邮箱', value: 'email' },
  { label: '地址', value: 'address' },
  { label: '国籍', value: 'nationality' },
  { label: '籍贯', value: 'native_place' },
  { label: '婚姻状况', value: 'marital_status' },
  { label: '工作单位', value: 'company' }
]

const exportForm = ref({
  fields: ['student_id', 'name', 'gender', 'student_type', 'major', 'phone', 'email'],
  student_type: '',
  status: ''
})

const exportHistory = ref([])

const selectAll = () => {
  exportForm.value.fields = availableFields.map(f => f.value)
}

const clearSelect = () => {
  exportForm.value.fields = []
}

const handleExport = async () => {
  if (exportForm.value.fields.length === 0) {
    ElMessage.warning('请至少选择一个导出字段')
    return
  }
  
  loading.value = true
  try {
    const filters = {}
    if (exportForm.value.student_type) {
      filters.student_type = exportForm.value.student_type
    }
    if (exportForm.value.status) {
      filters.status = exportForm.value.status
    }
    
    const res = await exportStudents({
      export_fields: exportForm.value.fields,
      filters
    })
    
    ElMessage.success('导出成功!')
    
    exportHistory.value.unshift({
      created_at: new Date().toLocaleString(),
      file_name: res.data?.file_name || 'students.dbf',
      total_count: res.data?.total_count || 0
    })
    
    if (res.data?.file_name) {
      downloadExportFile(res.data.file_name)
    }
  } catch (error) {
    console.error('导出失败:', error)
  } finally {
    loading.value = false
  }
}

const downloadFile = (fileName) => {
  downloadExportFile(fileName)
}
</script>

<style scoped lang="scss">
:deep(.el-checkbox-group) {
  width: 100%;
}
</style>
