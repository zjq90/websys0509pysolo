<template>
  <div class="dashboard">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon scholarship">
              <el-icon><Medal /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.scholarshipCount }}</div>
              <div class="stat-label">奖学金类型</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon assistant">
              <el-icon><User /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.assistantCount }}</div>
              <div class="stat-label">助理岗位</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon loan">
              <el-icon><Money /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.loanCount }}</div>
              <div class="stat-label">贷款申请</div>
            </div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card class="stat-card">
          <div class="stat-content">
            <div class="stat-icon leave">
              <el-icon><Calendar /></el-icon>
            </div>
            <div class="stat-info">
              <div class="stat-value">{{ stats.leaveCount }}</div>
              <div class="stat-label">请假申请</div>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>我的申请记录</span>
            </div>
          </template>
          <el-table :data="myApplications" style="width: 100%">
            <el-table-column prop="type" label="类型" width="120" />
            <el-table-column prop="name" label="名称" />
            <el-table-column prop="status" label="状态" width="100">
              <template #default="scope">
                <el-tag :type="getStatusType(scope.row.status)">
                  {{ scope.row.status }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="date" label="申请时间" width="180" />
          </el-table>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>待处理事项</span>
            </div>
          </template>
          <el-table :data="pendingItems" style="width: 100%">
            <el-table-column prop="type" label="类型" width="100" />
            <el-table-column prop="name" label="事项" />
            <el-table-column prop="count" label="数量" width="80" />
            <el-table-column label="操作" width="100">
              <template #default="scope">
                <el-button type="primary" link size="small" @click="goToPage(scope.row.page)">
                  去处理
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>快速入口</span>
            </div>
          </template>
          <div class="quick-actions">
            <el-button type="primary" @click="$router.push('/scholarship')">
              <el-icon><Medal /></el-icon>
              申请奖学金
            </el-button>
            <el-button type="success" @click="$router.push('/stipend')">
              <el-icon><Wallet /></el-icon>
              申请助学金
            </el-button>
            <el-button type="warning" @click="$router.push('/assistant')">
              <el-icon><User /></el-icon>
              申请助理岗位
            </el-button>
            <el-button type="danger" @click="$router.push('/leave')">
              <el-icon><Calendar /></el-icon>
              请假申请
            </el-button>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

const stats = ref({
  scholarshipCount: 3,
  assistantCount: 6,
  loanCount: 0,
  leaveCount: 2
})

const myApplications = ref([
  { type: '奖学金', name: '国家奖学金', status: '待审核', date: '2024-11-01' },
  { type: '请假', name: '事假', status: '已通过', date: '2024-10-15' },
  { type: '助学金', name: '国家助学金', status: '待审核', date: '2024-10-20' }
])

const pendingItems = ref([
  { type: '奖助', name: '奖学金申请待审核', count: 5, page: '/admin/scholarship-applications' },
  { type: '助理', name: '助理岗位申请待审核', count: 3, page: '/admin/assistant-applications' },
  { type: '贷款', name: '助学贷款申请待审核', count: 2, page: '/admin/loan-applications' },
  { type: '请假', name: '请假申请待审核', count: 4, page: '/admin/leave-applications' }
])

const getStatusType = (status) => {
  const typeMap = {
    '待审核': 'warning',
    '已通过': 'success',
    '已拒绝': 'danger'
  }
  return typeMap[status] || 'info'
}

const goToPage = (page) => {
  // 路由跳转
}

onMounted(() => {
  // 加载数据
})
</script>

<style scoped>
.dashboard {
  padding: 0;
}

.stat-card {
  cursor: pointer;
  transition: all 0.3s;
}

.stat-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.stat-content {
  display: flex;
  align-items: center;
}

.stat-icon {
  width: 60px;
  height: 60px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 30px;
  color: white;
  margin-right: 20px;
}

.stat-icon.scholarship {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.stat-icon.assistant {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}

.stat-icon.loan {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
}

.stat-icon.leave {
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
}

.stat-info {
  flex: 1;
}

.stat-value {
  font-size: 28px;
  font-weight: bold;
  color: #333;
}

.stat-label {
  color: #999;
  font-size: 14px;
  margin-top: 5px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
  font-size: 16px;
}

.quick-actions {
  display: flex;
  gap: 20px;
  justify-content: center;
  padding: 20px 0;
}

.quick-actions .el-button {
  padding: 20px 40px;
  font-size: 16px;
  display: flex;
  align-items: center;
  gap: 10px;
}
</style>
