<template>
  <div class="page-container">
    <div class="card">
      <div class="card-title">最新LPR利率</div>
      
      <div class="lpr-grid">
        <div class="lpr-card">
          <div class="lpr-label">1年期LPR</div>
          <div class="lpr-value">{{ latestLPR['1y'] || '--' }}%</div>
          <div class="lpr-date">更新于 {{ latestDate }}</div>
        </div>
        <div class="lpr-card">
          <div class="lpr-label">5年期以上LPR</div>
          <div class="lpr-value highlight">{{ latestLPR['5y'] || '--' }}%</div>
          <div class="lpr-date">房贷基准利率</div>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">公积金贷款利率</div>
      
      <div class="lpr-grid">
        <div class="lpr-card small">
          <div class="lpr-label">1-5年</div>
          <div class="lpr-value">{{ latestLPR['fund_1_5'] || '--' }}%</div>
        </div>
        <div class="lpr-card small">
          <div class="lpr-label">5年以上</div>
          <div class="lpr-value">{{ latestLPR['fund_5_plus'] || '--' }}%</div>
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">操作</div>
      <div class="chip-group">
        <div class="chip" @click="refreshLPR">刷新数据</div>
        <div class="chip" @click="showAddModal = true">手动更新</div>
        <div class="chip" @click="loadHistory">查看历史</div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">智能匹配利率</div>
      
      <div class="form-item">
        <span class="form-label">贷款类型</span>
        <select v-model="matchForm.loanTypeIndex">
          <option v-for="(t, i) in loanTypes" :key="i" :value="i">{{ t }}</option>
        </select>
      </div>
      
      <div class="form-item">
        <span class="form-label">贷款年限</span>
        <input 
          type="range"
          :value="matchForm.loanYears" 
          :min="1" 
          :max="30" 
          @input="onMatchYearChange"
          class="slider-input"
        />
        <div class="year-label">{{ matchForm.loanYears }}年</div>
      </div>
      
      <div class="form-item">
        <span class="form-label">是否首套房</span>
        <label class="switch-label">
          <input type="checkbox" :checked="matchForm.isFirstHome" @change="matchForm.isFirstHome = $event.target.checked" />
          <span class="switch-slider"></span>
        </label>
      </div>
      
      <div class="btn-secondary" @click="matchRate">智能匹配</div>
      
      <div v-if="matchResult" class="match-result">
        <div class="result-row">
          <span class="result-label">基准利率</span>
          <span class="result-value">{{ matchResult.base_lpr || matchResult.rate }}%</span>
        </div>
        <div v-if="matchResult.adjustment !== undefined" class="result-row">
          <span class="result-label">利率加点</span>
          <span class="result-value" :class="matchResult.adjustment > 0 ? 'text-red' : 'text-green'">
            {{ matchResult.adjustment > 0 ? '+' : '' }}{{ matchResult.adjustment }}%
          </span>
        </div>
        <div class="result-row final">
          <span class="result-label">最终利率</span>
          <span class="result-value highlight">{{ matchResult.final_rate || matchResult.rate }}%</span>
        </div>
      </div>
    </div>

    <div v-if="history.length > 0" class="card">
      <div class="card-title">LPR历史数据</div>
      <div class="scroll-table">
        <table>
          <thead>
            <tr>
              <th>类型</th>
              <th>利率(%)</th>
              <th>生效日期</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in history" :key="item.id">
              <td>{{ getLprTypeName(item.lpr_type) }}</td>
              <td>{{ item.rate }}</td>
              <td>{{ item.effective_date }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showAddModal" class="modal-mask" @click="showAddModal = false">
      <div class="modal-content" @click.stop>
        <div class="modal-title">更新LPR数据</div>
        
        <div class="form-item">
          <span class="form-label">LPR类型</span>
          <select v-model="addForm.typeIndex">
            <option v-for="(t, i) in lprTypes" :key="i" :value="i">{{ t }}</option>
          </select>
        </div>
        
        <div class="form-item">
          <span class="form-label">年利率(%)</span>
          <input class="form-input" type="number" step="0.01" v-model="addForm.rate" placeholder="例如: 3.5" />
        </div>
        
        <div class="form-item">
          <span class="form-label">生效日期</span>
          <input class="form-input" type="date" v-model="addForm.date" />
        </div>
        
        <div class="btn-primary" @click="updateLPR">确认更新</div>
        <div class="btn-secondary" @click="showAddModal = false">取消</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { request, showToast, showLoading, hideLoading } from '../../utils/api.js'

const latestLPR = ref({})
const latestDate = ref('--')
const history = ref([])
const showAddModal = ref(false)
const matchResult = ref(null)

const loanTypes = ['商业贷款', '公积金贷款']
const matchForm = ref({
  loanTypeIndex: 0,
  loanYears: 30,
  isFirstHome: true
})

const lprTypes = ['1年期LPR', '5年期以上LPR', '公积金1-5年', '公积金5年以上']
const lprTypeValues = ['1y', '5y', 'fund_1_5', 'fund_5_plus']
const addForm = ref({
  typeIndex: 1,
  rate: '',
  date: new Date().toISOString().split('T')[0]
})

const loadLatestLPR = async () => {
  try {
    latestLPR.value = await request('/lpr/latest', 'GET')
    const now = new Date()
    latestDate.value = `${now.getFullYear()}年${now.getMonth() + 1}月`
  } catch (e) {}
}

const refreshLPR = async () => {
  showLoading('刷新中...')
  await loadLatestLPR()
  hideLoading()
  showToast('刷新成功')
}

const loadHistory = async () => {
  try {
    history.value = await request('/lpr/history', 'GET')
  } catch (e) {}
}

const onMatchYearChange = (e) => {
  matchForm.value.loanYears = parseInt(e.target.value)
}

const matchRate = async () => {
  try {
    matchResult.value = await request('/lpr/match', 'POST', {
      loan_type: matchForm.value.loanTypeIndex === 0 ? 'commercial' : 'fund',
      loan_years: matchForm.value.loanYears,
      is_first_home: matchForm.value.isFirstHome
    })
  } catch (e) {}
}

const updateLPR = async () => {
  if (!addForm.value.rate) {
    showToast('请输入利率')
    return
  }
  
  try {
    await request('/lpr/update', 'POST', {
      lpr_type: lprTypeValues[addForm.value.typeIndex],
      rate: parseFloat(addForm.value.rate),
      effective_date: addForm.value.date
    })
    showAddModal.value = false
    loadLatestLPR()
    loadHistory()
    showToast('更新成功')
  } catch (e) {
    showToast('更新失败')
  }
}

const getLprTypeName = (type) => {
  const index = lprTypeValues.indexOf(type)
  return index >= 0 ? lprTypes[index] : type
}

onMounted(() => {
  loadLatestLPR()
  loadHistory()
})
</script>

<style scoped>
.lpr-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}

.lpr-card {
  background: linear-gradient(135deg, #EBF8FF, #E6FFFA);
  border-radius: 8px;
  padding: 15px 10px;
  text-align: center;
}

.lpr-card.small {
  background: #F7FAFC;
}

.lpr-label {
  font-size: 12px;
  color: #718096;
  margin-bottom: 6px;
}

.lpr-value {
  font-size: 24px;
  font-weight: 700;
  color: #2D3748;
  margin-bottom: 4px;
}

.lpr-value.highlight {
  color: #2B6CB0;
}

.lpr-date {
  font-size: 11px;
  color: #A0AEC0;
}

.slider-input {
  width: 100%;
  height: 6px;
  -webkit-appearance: none;
  appearance: none;
  background: #E2E8F0;
  border-radius: 3px;
  outline: none;
}

.slider-input::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 20px;
  height: 20px;
  background: #2B6CB0;
  border-radius: 50%;
  cursor: pointer;
}

.slider-input::-moz-range-thumb {
  width: 20px;
  height: 20px;
  background: #2B6CB0;
  border-radius: 50%;
  cursor: pointer;
  border: none;
}

.year-label {
  display: block;
  text-align: center;
  font-size: 12px;
  color: #718096;
  margin-top: 4px;
}

.match-result {
  margin-top: 15px;
  padding: 12px;
  background: #F7FAFC;
  border-radius: 8px;
}

.result-row {
  display: flex;
  justify-content: space-between;
  padding: 6px 0;
}

.result-row.final {
  border-top: 1px dashed #CBD5E0;
  margin-top: 6px;
  padding-top: 10px;
}

.result-label {
  font-size: 13px;
  color: #4A5568;
}

.result-value {
  font-size: 13px;
  font-weight: 600;
  color: #2D3748;
}

.result-value.highlight {
  font-size: 16px;
  color: #2B6CB0;
}

.text-red {
  color: #E53E3E !important;
}

.text-green {
  color: #38A169 !important;
}

.switch-label {
  position: relative;
  display: inline-block;
  width: 44px;
  height: 24px;
}

.switch-label input {
  opacity: 0;
  width: 0;
  height: 0;
}

.switch-slider {
  position: absolute;
  cursor: pointer;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: #CBD5E0;
  transition: .4s;
  border-radius: 24px;
}

.switch-slider:before {
  position: absolute;
  content: "";
  height: 18px;
  width: 18px;
  left: 3px;
  bottom: 3px;
  background-color: white;
  transition: .4s;
  border-radius: 50%;
}

.switch-label input:checked + .switch-slider {
  background-color: #2B6CB0;
}

.switch-label input:checked + .switch-slider:before {
  transform: translateX(20px);
}

select {
  padding: 5px 10px;
  border-radius: 5px;
  border: 1px solid #E2E8F0;
  background: #F7FAFC;
  font-size: 14px;
  color: #2D3748;
  outline: none;
}

.modal-mask {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 999;
}

.modal-content {
  width: 80%;
  max-width: 400px;
  background: #FFFFFF;
  border-radius: 10px;
  padding: 20px;
}

.modal-title {
  font-size: 16px;
  font-weight: 600;
  text-align: center;
  margin-bottom: 15px;
  color: #2D3748;
}
</style>
