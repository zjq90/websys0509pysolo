<template>
  <div class="page-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>角色管理</span>
          <el-button type="primary" @click="handleAdd">新增角色</el-button>
        </div>
      </template>
      
      <el-table :data="tableData" border stripe>
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="name" label="角色名称" />
        <el-table-column prop="code" label="角色编码" />
        <el-table-column prop="description" label="描述" />
        <el-table-column prop="is_active" label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.is_active ? 'success' : 'info'">
              {{ row.is_active ? '启用' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button link type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button link type="warning" size="small" @click="handlePermission(row)">分配权限</el-button>
            <el-button link type="danger" size="small" @click="handleDelete(row)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getRoles } from '@/api/roles'

const tableData = ref([])

const loadData = async () => {
  try {
    const data = await getRoles()
    tableData.value = data
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const handleAdd = () => {
  ElMessage.info('新增角色功能')
}

const handleEdit = (row) => {
  ElMessage.info('编辑角色功能')
}

const handlePermission = (row) => {
  ElMessage.info('分配权限功能')
}

const handleDelete = (row) => {
  ElMessage.info('删除角色功能')
}

onMounted(() => {
  loadData()
})
</script>
