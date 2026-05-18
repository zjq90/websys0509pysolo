<template>
  <div class="page-container">
    <div class="page-header">
      <h2 class="page-title">用户管理</h2>
    </div>
    
    <el-card>
      <el-form :inline="true" :model="filters" class="filter-form">
        <el-form-item label="关键词">
          <el-input v-model="filters.keyword" placeholder="姓名/学号" clearable style="width: 200px;" />
        </el-form-item>
        <el-form-item label="用户类型">
          <el-select v-model="filters.user_type" placeholder="全部" clearable style="width: 150px;">
            <el-option label="学生" value="学生" />
            <el-option label="管理员" value="管理员" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="fetchUsers" :icon="Search">搜索</el-button>
          <el-button @click="resetFilters" :icon="Refresh">重置</el-button>
        </el-form-item>
      </el-form>
      
      <el-table :data="users" stripe v-loading="loading">
        <el-table-column prop="student_id" label="学号" width="150" />
        <el-table-column prop="name" label="姓名" width="120" />
        <el-table-column prop="user_type" label="用户类型" width="100">
          <template #default="{ row }">
            <el-tag :type="row.user_type === '管理员' ? 'danger' : 'primary'" size="small">
              {{ row.user_type }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="department" label="科室" width="150" />
        <el-table-column prop="grade" label="年级" width="100" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="email" label="邮箱" min-width="180" show-overflow-tooltip />
        <el-table-column prop="created_at" label="创建时间" width="180">
          <template #default="{ row }">
            {{ formatDate(row.created_at) }}
          </template>
        </el-table-column>
      </el-table>
      
      <el-pagination
        v-model:current-page="pagination.page"
        v-model:page-size="pagination.pageSize"
        :total="pagination.total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        style="margin-top: 20px; justify-content: flex-end;"
        @size-change="fetchUsers"
        @current-change="fetchUsers"
      />
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { Search, Refresh } from '@element-plus/icons-vue'
import api from '@/utils/api'

const users = ref([])
const loading = ref(false)

const filters = ref({
  keyword: '',
  user_type: ''
})

const pagination = ref({
  page: 1,
  pageSize: 20,
  total: 0
})

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleString('zh-CN')
}

const fetchUsers = async () => {
  loading.value = true
  try {
    const res = await api.get('/users', {
      params: {
        page: pagination.value.page,
        page_size: pagination.value.pageSize,
        keyword: filters.value.keyword,
        user_type: filters.value.user_type
      }
    })
    users.value = res.data.users || res.data || []
    pagination.value.total = res.data.total || users.value.length
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const resetFilters = () => {
  filters.value = { keyword: '', user_type: '' }
  fetchUsers()
}

onMounted(() => {
  fetchUsers()
})
</script>
