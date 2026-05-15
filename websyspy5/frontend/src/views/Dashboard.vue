<template>
  <div class="dashboard">
    <h2 style="margin-bottom: 20px;">欢迎使用研究生学位管理系统</h2>
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card shadow="hover">
          <div style="text-align: center;">
            <div style="font-size: 32px; font-weight: bold; color: #409eff;">128</div>
            <div style="color: #909399; margin-top: 10px;">学生总数</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div style="text-align: center;">
            <div style="font-size: 32px; font-weight: bold; color: #67c23a;">86</div>
            <div style="color: #909399; margin-top: 10px;">已授学位</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div style="text-align: center;">
            <div style="font-size: 32px; font-weight: bold; color: #e6a23c;">42</div>
            <div style="color: #909399; margin-top: 10px;">待审核论文</div>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover">
          <div style="text-align: center;">
            <div style="font-size: 32px; font-weight: bold; color: #f56c6c;">15</div>
            <div style="color: #909399; margin-top: 10px;">待审核学位</div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
export default {
  name: 'DashboardPage'
}
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
</style>
