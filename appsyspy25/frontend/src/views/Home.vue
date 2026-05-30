<template>
  <div class="home">
    <el-card class="control-card">
      <template #header>
        <div class="card-header">
          <span>🎯 号码生成</span>
        </div>
      </template>
      
      <div class="controls">
        <el-form :inline="true">
          <el-form-item label="压缩等级">
            <el-select v-model="compressionLevel" style="width: 150px">
              <el-option label="轻度压缩" value="light" />
              <el-option label="深度压缩" value="deep" />
            </el-select>
          </el-form-item>
          <el-form-item label="生成组数">
            <el-input-number v-model="numPredictions" :min="1" :max="10" />
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="generateNumbers" :loading="generating">
              一键生成推测号码
            </el-button>
            <el-button @click="exportCombos">导出候选组合</el-button>
          </el-form-item>
        </el-form>
      </div>

      <div v-if="result" class="result-info">
        <el-alert
          title="压缩信息"
          :description="`压缩等级: ${compressionLevel === 'light' ? '轻度' : '深度'}, 候选组合数: ${result.combination_count}`"
          type="info"
          :closable="false"
          show-icon
        />
      </div>
    </el-card>

    <el-card class="result-card" v-if="result">
      <template #header>
        <div class="card-header">
          <span>📋 预测结果</span>
          <span class="time">{{ result.prediction_time }}</span>
        </div>
      </template>

      <div class="predictions">
        <div 
          v-for="(pred, index) in result.predictions" 
          :key="index"
          class="prediction-item"
        >
          <div class="prediction-header">
            <span class="prediction-number">第{{ index + 1 }}组</span>
            <el-button size="small" text @click="editPrediction(index)">
              手动调整
            </el-button>
          </div>
          <div class="balls">
            <span 
              v-for="(ball, bIndex) in pred.red_balls" 
              :key="bIndex"
              class="ball red-ball"
            >
              {{ ball }}
            </span>
            <span class="divider">+</span>
            <span class="ball blue-ball">{{ pred.blue_ball }}</span>
          </div>
        </div>
      </div>
    </el-card>

    <el-dialog v-model="editDialogVisible" title="手动调整号码" width="500px">
      <div v-if="editingPrediction">
        <div class="edit-section">
          <label>红球 (选择6个):</label>
          <div class="ball-selector">
            <span
              v-for="num in 33"
              :key="num"
              class="select-ball"
              :class="{ selected: editingPrediction.red_balls.includes(num), red: true }"
              @click="toggleRedBall(num)"
            >
              {{ num }}
            </span>
          </div>
        </div>
        <div class="edit-section">
          <label>蓝球 (选择1个):</label>
          <div class="ball-selector">
            <span
              v-for="num in 16"
              :key="num"
              class="select-ball"
              :class="{ selected: editingPrediction.blue_ball === num, blue: true }"
              @click="selectBlueBall(num)"
            >
              {{ num }}
            </span>
          </div>
        </div>
      </div>
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveEdit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { generatePredictions, exportCombinations } from '../api'

const compressionLevel = ref('light')
const numPredictions = ref(5)
const generating = ref(false)
const result = ref(null)
const editDialogVisible = ref(false)
const editingPrediction = ref(null)
const editingIndex = ref(-1)

const generateNumbers = async () => {
  generating.value = true
  try {
    const res = await generatePredictions({
      compression_level: compressionLevel.value,
      num_predictions: numPredictions.value
    })
    if (res.data.success) {
      result.value = res.data.data
      ElMessage.success('生成成功！')
    }
  } catch (error) {
    ElMessage.error('生成失败: ' + error.message)
  } finally {
    generating.value = false
  }
}

const exportCombos = async () => {
  try {
    const res = await exportCombinations({ compression_level: compressionLevel.value })
    const url = window.URL.createObjectURL(new Blob([res.data]))
    const link = document.createElement('a')
    link.href = url
    link.setAttribute('download', `combinations_${compressionLevel.value}.csv`)
    document.body.appendChild(link)
    link.click()
    link.remove()
    ElMessage.success('导出成功！')
  } catch (error) {
    ElMessage.error('导出失败: ' + error.message)
  }
}

const editPrediction = (index) => {
  editingIndex.value = index
  editingPrediction.value = reactive({
    red_balls: [...result.value.predictions[index].red_balls],
    blue_ball: result.value.predictions[index].blue_ball
  })
  editDialogVisible.value = true
}

const toggleRedBall = (num) => {
  const index = editingPrediction.value.red_balls.indexOf(num)
  if (index > -1) {
    editingPrediction.value.red_balls.splice(index, 1)
  } else if (editingPrediction.value.red_balls.length < 6) {
    editingPrediction.value.red_balls.push(num)
    editingPrediction.value.red_balls.sort((a, b) => a - b)
  }
}

const selectBlueBall = (num) => {
  editingPrediction.value.blue_ball = num
}

const saveEdit = () => {
  if (editingPrediction.value.red_balls.length !== 6) {
    ElMessage.warning('请选择6个红球！')
    return
  }
  result.value.predictions[editingIndex.value] = { ...editingPrediction.value }
  editDialogVisible.value = false
  ElMessage.success('修改成功！')
}
</script>

<style scoped>
.home {
  max-width: 900px;
  margin: 0 auto;
}

.control-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-weight: bold;
}

.time {
  font-size: 14px;
  color: #999;
  font-weight: normal;
}

.controls {
  padding: 10px 0;
}

.result-info {
  margin-top: 15px;
}

.predictions {
  margin-top: 20px;
}

.prediction-item {
  padding: 20px;
  border: 1px solid #ebeef5;
  border-radius: 8px;
  margin-bottom: 15px;
  background: #fafafa;
}

.prediction-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15px;
}

.prediction-number {
  font-weight: bold;
  font-size: 16px;
  color: #303133;
}

.balls {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
}

.ball {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 20px;
  font-weight: bold;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.red-ball {
  background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
}

.blue-ball {
  background: linear-gradient(135deg, #4dabf7 0%, #339af0 100%);
}

.divider {
  font-size: 24px;
  font-weight: bold;
  color: #999;
  margin: 0 10px;
}

.edit-section {
  margin-bottom: 25px;
}

.edit-section label {
  display: block;
  margin-bottom: 10px;
  font-weight: bold;
}

.ball-selector {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.select-ball {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 14px;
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
</style>
