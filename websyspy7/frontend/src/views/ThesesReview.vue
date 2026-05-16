<template>
  <div class="page-container">
    <div class="page-header">
      <span class="page-title">论文评审</span>
    </div>
    
    <el-table :data="reviews" border style="width: 100%">
      <el-table-column prop="thesis_title" label="论文题目" min-width="200" />
      <el-table-column prop="reviewer_name" label="评审人" width="120" />
      <el-table-column prop="score" label="分数" width="100">
        <template #default="{ row }">
          <span v-if="row.score !== null">{{ row.score }}</span>
          <span v-else>-</span>
        </template>
      </el-table-column>
      <el-table-column prop="comment" label="评审意见" min-width="200" show-overflow-tooltip />
      <el-table-column prop="status" label="状态" width="120">
        <template #default="{ row }">
          <el-tag :type="row.status === '已评审' ? 'success' : 'warning'">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150" fixed="right">
        <template #default="{ row }">
          <el-button v-if="row.status === '待评审'" size="small" type="primary" @click="openReviewDialog(row)">
            评审
          </el-button>
          <el-button v-else size="small" @click="viewDetail(row)">查看</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" title="论文评审" width="600px">
      <el-form :model="reviewForm" label-width="100px">
        <el-form-item label="论文题目">
          <span>{{ reviewForm.thesis_title }}</span>
        </el-form-item>
        <el-form-item label="评审人">
          <span>{{ reviewForm.reviewer_name }}</span>
        </el-form-item>
        <el-form-item label="分数" prop="score">
          <el-input-number v-model="reviewForm.score" :min="0" :max="100" :precision="1" />
        </el-form-item>
        <el-form-item label="评审意见" prop="comment">
          <el-input v-model="reviewForm.comment" type="textarea" :rows="5" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitReview" :loading="loading">提交</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { thesisAPI } from '@/api'

const reviews = ref([])
const dialogVisible = ref(false)
const loading = ref(false)

const reviewForm = reactive({
  id: null,
  thesis_title: '',
  reviewer_name: '',
  score: null,
  comment: ''
})

const loadReviews = async () => {
  try {
    const res = await thesisAPI.getAll()
    const allReviews = []
    for (const thesis of res.data) {
      const reviewRes = await thesisAPI.getReviews(thesis.id)
      reviewRes.data.forEach(r => {
        allReviews.push({
          ...r,
          thesis_title: thesis.title
        })
      })
    }
    reviews.value = allReviews
  } catch (error) {
    ElMessage.error('加载数据失败')
  }
}

const openReviewDialog = (row) => {
  Object.assign(reviewForm, row)
  dialogVisible.value = true
}

const viewDetail = (row) => {
  Object.assign(reviewForm, row)
  dialogVisible.value = true
}

const submitReview = async () => {
  loading.value = true
  try {
    await thesisAPI.updateReview(reviewForm.id, {
      score: reviewForm.score,
      comment: reviewForm.comment
    })
    ElMessage.success('评审完成')
    dialogVisible.value = false
    loadReviews()
  } catch (error) {
    ElMessage.error('提交失败')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadReviews()
})
</script>
