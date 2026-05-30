<template>
  <div class="history">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>📜 预测历史记录</span>
        </div>
      </template>

      <el-table :data="records" stripe style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="prediction_time" label="生成时间" width="200">
          <template #default="{ row }">
            {{ formatTime(row.prediction_time) }}
          </template>
        </el-table-column>
        <el-table-column label="预测号码">
          <template #default="{ row }">
            <div class="small-balls">
              <span 
                v-for="ball in row.red_balls" 
                :key="ball"
                class="small-ball red"
              >
                {{ ball }}
              </span>
              <span class="small-ball blue">{{ row.blue_ball }}</span>
            </div>
          </template>
        </el-table-column>
        <el-table-column prop="compression_level" label="压缩等级" width="100">
          <template #default="{ row }">
            {{ row.compression_level === 'light' ? '轻度' : '深度' }}
          </template>
        </el-table-column>
        <el-table-column label="命中情况" width="150">
          <template #default="{ row }">
            <el-tag v-if="row.checked" :type="getHitTagType(row)">
              红球{{ row.hit_red_count }}个
              <span v-if="row.hit_blue">+蓝球</span>
            </el-tag>
            <el-tag v-else type="info">未检测</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150">
          <template #default="{ row }">
            <el-button size="small" type="primary" @click="checkHit(row.id)">
              检测命中
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :page-sizes="[10, 20, 50]"
        :total="total"
        layout="total, sizes, prev, pager, next, jumper"
        @size-change="fetchRecords"
        @current-change="fetchRecords"
        style="margin-top: 20px; justify-content: flex-end"
      />
    </el-card>

    <el-dialog v-model="detailVisible" title="命中详情" width="600px">
      <div v-if="hitDetail">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="期号">{{ hitDetail.issue_number }}</el-descriptions-item>
          <el-descriptions-item label="开奖日期">{{ hitDetail.draw_date }}</el-descriptions-item>
          <el-descriptions-item label="命中红球" :span="2">
            <div class="small-balls">
              <span 
                v-for="ball in hitDetail.hit_red" 
                :key="ball"
                class="small-ball red"
              >
                {{ ball }}
              </span>
              <span v-if="hitDetail.hit_red.length === 0">无</span>
            </div>
          </el-descriptions-item>
          <el-descriptions-item label="命中蓝球">
            {{ hitDetail.hit_blue ? '是' : '否' }}
          </el-descriptions-item>
          <el-descriptions-item label="中奖等级">
            <el-tag :type="getPrizeLevel(hitDetail).type">
              {{ getPrizeLevel(hitDetail).level }}
            </el-tag>
          </el-descriptions-item>
        </el-descriptions>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getPredictions, checkPrediction } from '../api'

const records = ref([])
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)
const detailVisible = ref(false)
const hitDetail = ref(null)

const formatTime = (time) => {
  return new Date(time).toLocaleString('zh-CN')
}

const getHitTagType = (row) => {
  if (row.hit_red_count >= 5 || (row.hit_red_count >= 4 && row.hit_blue)) {
    return 'success'
  } else if (row.hit_red_count >= 3 || row.hit_blue) {
    return 'warning'
  }
  return 'info'
}

const getPrizeLevel = (detail) => {
  if (detail.hit_red_count === 6 && detail.hit_blue) {
    return { level: '一等奖', type: 'success' }
  } else if (detail.hit_red_count === 6) {
    return { level: '二等奖', type: 'success' }
  } else if (detail.hit_red_count === 5 && detail.hit_blue) {
    return { level: '三等奖', type: 'warning' }
  } else if ((detail.hit_red_count === 5) || (detail.hit_red_count === 4 && detail.hit_blue)) {
    return { level: '四等奖', type: 'warning' }
  } else if ((detail.hit_red_count === 4) || (detail.hit_red_count === 3 && detail.hit_blue)) {
    return { level: '五等奖', type: 'info' }
  } else if (detail.hit_blue || (detail.hit_red_count === 2 && detail.hit_blue)) {
    return { level: '六等奖', type: 'info' }
  }
  return { level: '未中奖', type: 'danger' }
}

const fetchRecords = async () => {
  try {
    const res = await getPredictions({
      page: page.value,
      page_size: pageSize.value
    })
    if (res.data.success) {
      records.value = res.data.data.records
      total.value = res.data.data.total
    }
  } catch (error) {
    ElMessage.error('获取记录失败')
  }
}

const checkHit = async (id) => {
  try {
    const res = await checkPrediction(id)
    if (res.data.success) {
      hitDetail.value = res.data.data
      detailVisible.value = true
      fetchRecords()
    }
  } catch (error) {
    ElMessage.error('检测失败')
  }
}

onMounted(() => {
  fetchRecords()
})
</script>

<style scoped>
.history {
  max-width: 1000px;
  margin: 0 auto;
}

.card-header {
  font-weight: bold;
}

.small-balls {
  display: flex;
  gap: 4px;
  align-items: center;
}

.small-ball {
  width: 24px;
  height: 24px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 12px;
  font-weight: bold;
}

.small-ball.red {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
}

.small-ball.blue {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
}
</style>
