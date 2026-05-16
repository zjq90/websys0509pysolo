<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>学期管理</span>
          <el-button type="primary">新增学期</el-button>
        </div>
      </template>
      
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="学期名称" />
        <el-table-column prop="code" label="学期编码" />
        <el-table-column prop="year" label="学年" />
        <el-table-column prop="semester_type" label="学期类型" />
        <el-table-column prop="is_current" label="当前学期" width="100">
          <template #default="{ row }">
            <el-tag v-if="row.is_current" type="success">是</el-tag>
            <el-tag v-else type="info">否</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small">编辑</el-button>
            <el-button link type="danger" size="small">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getSemesters } from '@/api/semesters'

const tableData = ref([])

const loadData = async () => {
  try {
    const data = await getSemesters()
    tableData.value = data
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

onMounted(() => {
  loadData()
})
</script>
