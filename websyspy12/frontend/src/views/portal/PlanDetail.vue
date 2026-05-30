<template>
  <div class="plan-detail-container">
    <div class="back-section">
      <el-button @click="goBack">
        <el-icon><ArrowLeft /></el-icon>
        返回列表
      </el-button>
    </div>

    <el-card v-if="plan" class="plan-card">
      <template #header>
        <div class="card-header">
          <h2>{{ plan.name }}</h2>
          <el-tag :type="plan.type === 'mobile' ? 'primary' : 'success'" size="large">
            {{ plan.type === 'mobile' ? '流动站' : '工作站' }}
          </el-tag>
        </div>
      </template>

      <div class="plan-basic">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="招录年份">{{ plan.year }}</el-descriptions-item>
          <el-descriptions-item label="报名时间">{{ plan.start_date }} 至 {{ plan.end_date }}</el-descriptions-item>
          <el-descriptions-item label="发布时间">{{ plan.published_at }}</el-descriptions-item>
          <el-descriptions-item label="状态">
            <el-tag type="success">已发布</el-tag>
          </el-descriptions-item>
        </el-descriptions>
      </div>

      <div class="plan-description" v-if="plan.description">
        <h3>计划说明</h3>
        <p>{{ plan.description }}</p>
      </div>

      <div class="recruitments-section">
        <h3>招录导师列表</h3>
        <el-table :data="recruitments" stripe>
          <el-table-column prop="advisor_name" label="导师姓名" />
          <el-table-column prop="department" label="科室" />
          <el-table-column prop="discipline" label="学科" />
          <el-table-column prop="research_area" label="研究方向" />
          <el-table-column prop="planned_quota" label="拟招名额" />
          <el-table-column label="操作" width="150">
            <template #default="{ row }">
              <el-button type="primary" size="small" @click="applyRecruitment(row)">
                申请报名
              </el-button>
            </template>
          </el-table-column>
        </el-table>
      </div>
    </el-card>

    <el-empty v-else description="加载中..." />
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { ArrowLeft } from '@element-plus/icons-vue'
import { recruitmentApi } from '@/api'
import { useUserStore } from '@/store'

const router = useRouter()
const route = useRoute()
const userStore = useUserStore()
const plan = ref(null)
const recruitments = ref([])

const loadPlanDetail = async () => {
  try {
    const res = await recruitmentApi.getPlanDetail(route.params.id)
    plan.value = res.data?.plan
    recruitments.value = res.data?.recruitments || []
  } catch (error) {
    console.error('加载计划详情失败', error)
  }
}

const applyRecruitment = (recruitment) => {
  if (!userStore.isLoggedIn) {
    ElMessage.warning('请先登录后再报名')
    router.push({ path: '/login', query: { redirect: route.fullPath } })
    return
  }
  if (userStore.userRole !== 'student') {
    ElMessage.warning('只有学生角色可以报名')
    return
  }
  router.push(`/student/applications/new?plan_id=${plan.value.id}&recruitment_id=${recruitment.id}`)
}

const goBack = () => {
  router.back()
}

onMounted(() => {
  loadPlanDetail()
})
</script>

<style scoped>
.plan-detail-container {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.back-section {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h2 {
  margin: 0;
}

.plan-basic {
  margin-bottom: 20px;
}

.plan-description {
  margin-bottom: 30px;
}

.plan-description h3 {
  margin: 0 0 10px 0;
  font-size: 16px;
}

.plan-description p {
  line-height: 1.6;
  color: #606266;
}

.recruitments-section h3 {
  margin: 0 0 15px 0;
  font-size: 16px;
}
</style>
