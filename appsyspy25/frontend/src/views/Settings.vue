<template>
  <div class="settings">
    <el-card class="data-card">
      <template #header>
        <div class="card-header">
          <span>📊 数据管理</span>
        </div>
      </template>

      <el-form label-width="100px">
        <el-form-item label="在线更新">
          <el-button type="primary" @click="updateData" :loading="updating">
            一键同步最新开奖结果
          </el-button>
          <span class="tip">从官方网站获取最新30期开奖数据</span>
        </el-form-item>

        <el-divider />

        <el-form-item label="手动导入">
          <el-button @click="importDialogVisible = true">
            手动导入开奖数据
          </el-button>
          <span class="tip">支持手动添加单条开奖记录</span>
        </el-form-item>
      </el-form>
    </el-card>

    <el-card class="history-card" style="margin-top: 20px">
      <template #header>
        <div class="card-header">
          <span>📜 历史开奖数据</span>
          <el-button size="small" @click="fetchHistory">刷新</el-button>
        </div>
      </template>

      <el-table :data="historyData" stripe size="small" style="width: 100%">
        <el-table-column prop="issue_number" label="期号" width="100" />
        <el-table-column prop="draw_date" label="日期" width="120" />
        <el-table-column label="开奖号码">
          <template #default="{ row }">
            <div class="small-balls">
              <span class="small-ball red">{{ row.red1 }}</span>
              <span class="small-ball red">{{ row.red2 }}</span>
              <span class="small-ball red">{{ row.red3 }}</span>
              <span class="small-ball red">{{ row.red4 }}</span>
              <span class="small-ball red">{{ row.red5 }}</span>
              <span class="small-ball red">{{ row.red6 }}</span>
              <span class="small-ball blue">{{ row.blue }}</span>
            </div>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="importDialogVisible" title="手动导入开奖数据" width="500px">
      <el-form :model="importForm" label-width="100px">
        <el-form-item label="期号">
          <el-input v-model="importForm.issue_number" placeholder="例如：2024001" />
        </el-form-item>
        <el-form-item label="开奖日期">
          <el-date-picker
            v-model="importForm.draw_date"
            type="date"
            format="YYYY-MM-DD"
            value-format="YYYY-MM-DD"
            placeholder="选择日期"
          />
        </el-form-item>
        <el-form-item label="红球">
          <div class="ball-selector">
            <span
              v-for="num in 33"
              :key="num"
              class="select-ball"
              :class="{ selected: importForm.reds.includes(num), red: true }"
              @click="toggleRed(num)"
            >
              {{ num }}
            </span>
          </div>
          <div class="selected-info" v-if="importForm.reds.length > 0">
            已选: {{ importForm.reds.sort((a, b) => a - b).join(', ') }} ({{ importForm.reds.length }}/6)
          </div>
        </el-form-item>
        <el-form-item label="蓝球">
          <div class="ball-selector">
            <span
              v-for="num in 16"
              :key="num"
              class="select-ball"
              :class="{ selected: importForm.blue === num, blue: true }"
              @click="importForm.blue = num"
            >
              {{ num }}
            </span>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="importDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="submitImport">确定导入</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { getHistory, importHistory, updateHistory } from '../api'

const updating = ref(false)
const historyData = ref([])
const importDialogVisible = ref(false)

const importForm = reactive({
  issue_number: '',
  draw_date: '',
  reds: [],
  blue: null
})

const toggleRed = (num) => {
  const index = importForm.reds.indexOf(num)
  if (index > -1) {
    importForm.reds.splice(index, 1)
  } else if (importForm.reds.length < 6) {
    importForm.reds.push(num)
  }
}

const updateData = async () => {
  updating.value = true
  try {
    const res = await updateHistory()
    if (res.data.success) {
      ElMessage.success(res.data.message)
      fetchHistory()
    } else {
      ElMessage.warning(res.data.message)
    }
  } catch (error) {
    ElMessage.error('更新失败')
  } finally {
    updating.value = false
  }
}

const fetchHistory = async () => {
  try {
    const res = await getHistory(30)
    if (res.data.success) {
      historyData.value = res.data.data
    }
  } catch (error) {
    ElMessage.error('获取历史数据失败')
  }
}

const submitImport = async () => {
  if (!importForm.issue_number) {
    ElMessage.warning('请输入期号')
    return
  }
  if (!importForm.draw_date) {
    ElMessage.warning('请选择开奖日期')
    return
  }
  if (importForm.reds.length !== 6) {
    ElMessage.warning('请选择6个红球')
    return
  }
  if (!importForm.blue) {
    ElMessage.warning('请选择蓝球')
    return
  }

  const reds = [...importForm.reds].sort((a, b) => a - b)
  const data = {
    issue_number: importForm.issue_number,
    draw_date: importForm.draw_date,
    red1: reds[0],
    red2: reds[1],
    red3: reds[2],
    red4: reds[3],
    red5: reds[4],
    red6: reds[5],
    blue: importForm.blue
  }

  try {
    const res = await importHistory(data)
    if (res.data.success) {
      ElMessage.success('导入成功')
      importDialogVisible.value = false
      importForm.issue_number = ''
      importForm.draw_date = ''
      importForm.reds = []
      importForm.blue = null
      fetchHistory()
    } else {
      ElMessage.error(res.data.message)
    }
  } catch (error) {
    ElMessage.error('导入失败')
  }
}

onMounted(() => {
  fetchHistory()
})
</script>

<style scoped>
.settings {
  max-width: 900px;
  margin: 0 auto;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
}

.tip {
  margin-left: 15px;
  color: #909399;
  font-size: 14px;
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

.ball-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  max-width: 380px;
}

.select-ball {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 13px;
  border: 2px solid #dcdfe6;
  transition: all 0.2s;
}

.select-ball.red {
  background: #fff;
  color: #303133;
}

.select-ball.red.selected {
  background: #ff6b6b;
  color: white;
  border-color: #ff6b6b;
}

.select-ball.blue {
  background: #fff;
  color: #303133;
}

.select-ball.blue.selected {
  background: #4dabf7;
  color: white;
  border-color: #4dabf7;
}

.selected-info {
  margin-top: 10px;
  color: #606266;
  font-size: 14px;
}
</style>
