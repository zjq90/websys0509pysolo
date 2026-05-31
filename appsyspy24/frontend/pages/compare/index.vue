<template>
  <div class="page-container">
    <div class="card">
      <div class="card-title">我的方案</div>
      
      <div v-if="schemes.length === 0" class="empty-state">
        <div class="empty-state-icon">📋</div>
        <div class="empty-state-text">暂无贷款方案</div>
      </div>
      
      <div v-for="scheme in schemes" :key="scheme.id" class="scheme-item">
        <div class="scheme-header" @click="toggleSelect(scheme)">
          <div class="scheme-info">
            <div class="scheme-name">
              <span>{{ scheme.name }}</span>
              <span class="tag tag-blue">{{ loanTypeMap[scheme.loan_type] }}</span>
            </div>
            <div class="scheme-desc">
              {{ scheme.loan_years }}年 · {{ repaymentMethodMap[scheme.repayment_method] }}
            </div>
          </div>
          <div class="scheme-amount">
            <span class="amount-value">¥{{ (scheme.total_amount / 10000).toFixed(0) }}</span>
            <span class="amount-unit">万</span>
          </div>
          <input 
            type="checkbox"
            :checked="selectedIds.includes(scheme.id)" 
            @change="onCheck(scheme.id, $event)"
          />
        </div>
      </div>
    </div>

    <div v-if="selectedIds.length >= 2" class="card">
      <div class="card-title">对比结果</div>
      <div class="btn-primary" @click="doCompare">
        开始对比 ({{ selectedIds.length }}个方案)
      </div>
    </div>

    <div v-if="compareResults.length > 0" class="card">
      <div class="card-title">对比详情</div>
      
      <div class="scroll-table">
        <table>
          <thead>
            <tr>
              <th>项目</th>
              <th v-for="r in compareResults" :key="r.id">{{ r.name }}</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>贷款总额</td>
              <td v-for="r in compareResults" :key="r.id">{{ (r.total_amount / 10000).toFixed(0) }}万</td>
            </tr>
            <tr>
              <td>贷款年限</td>
              <td v-for="r in compareResults" :key="r.id">{{ r.loan_years }}年</td>
            </tr>
            <tr>
              <td>月供金额</td>
              <td v-for="r in compareResults" :key="r.id">¥{{ formatMoney(r.monthly_payment) }}</td>
            </tr>
            <tr>
              <td>还款总额</td>
              <td v-for="r in compareResults" :key="r.id">¥{{ formatMoney(r.total_payment) }}</td>
            </tr>
            <tr>
              <td>支付利息</td>
              <td v-for="r in compareResults" :key="r.id">¥{{ formatMoney(r.total_interest) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="compareResults.length > 0" class="card">
      <div class="card-title">本金利息占比</div>
      <div v-for="r in compareResults" :key="r.id" class="pie-item">
        <div class="pie-label">{{ r.name }}</div>
        <div class="pie-bar">
          <div class="pie-principal" :style="{ width: r.principal_ratio + '%' }"></div>
          <div class="pie-interest" :style="{ width: r.interest_ratio + '%' }"></div>
        </div>
        <div class="pie-legend">
          <span class="legend-principal">本金 {{ r.principal_ratio.toFixed(1) }}%</span>
          <span class="legend-interest">利息 {{ r.interest_ratio.toFixed(1) }}%</span>
        </div>
      </div>
    </div>

    <div v-if="selectedScheme" class="card">
      <div class="card-title">方案详情 - {{ selectedScheme.name }}</div>
      <div class="chip-group">
        <div class="chip" @click="showReport = !showReport">查看报表</div>
        <div class="chip" @click="deleteScheme(selectedScheme.id)">删除方案</div>
      </div>
    </div>

    <div v-if="showReport && reportData" class="card">
      <div class="card-title">可视化报表</div>
      
      <div class="section-title">每月还款构成</div>
      <div class="chart-container">
        <div class="chart-header">
          <span class="legend-principal">本金</span>
          <span class="legend-interest">利息</span>
        </div>
        <div class="chart-scroll">
          <div class="chart-bars">
            <div v-for="(item, index) in reportData.monthly_breakdown.periods.slice(0, 24)" :key="index" class="bar-group">
              <div class="bar-wrapper" :style="{ height: '180px' }">
                <div class="bar-interest" :style="{ height: (reportData.monthly_breakdown.interest[index] / maxPayment * 100) + '%' }"></div>
                <div class="bar-principal" :style="{ height: (reportData.monthly_breakdown.principal[index] / maxPayment * 100) + '%' }"></div>
              </div>
              <div class="bar-label">{{ index + 1 }}</div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { request, formatMoney, LOAN_TYPE_MAP, REPAYMENT_METHOD_MAP, showToast, showLoading, hideLoading, showModal } from '../../utils/api.js'

const schemes = ref([])
const selectedIds = ref([])
const compareResults = ref([])
const selectedScheme = ref(null)
const showReport = ref(false)
const reportData = ref(null)
const loanTypeMap = LOAN_TYPE_MAP
const repaymentMethodMap = REPAYMENT_METHOD_MAP

const maxPayment = computed(() => {
  if (!reportData.value) return 1
  const payments = reportData.value.monthly_breakdown?.total_payment || []
  return Math.max(...payments, 1)
})

const loadSchemes = async () => {
  try {
    schemes.value = await request('/scheme/', 'GET')
  } catch (e) {
    console.log(e)
  }
}

const onCheck = (id, event) => {
  if (event.target.checked) {
    if (!selectedIds.value.includes(id)) {
      selectedIds.value.push(id)
    }
  } else {
    selectedIds.value = selectedIds.value.filter(i => i !== id)
  }
}

const toggleSelect = (scheme) => {
  selectedScheme.value = scheme
}

const doCompare = async () => {
  try {
    showLoading('对比中...')
    compareResults.value = await request('/scheme/compare', 'POST', { scheme_ids: selectedIds.value })
    
    if (compareResults.value.length > 0) {
      reportData.value = await request(`/scheme/report/${compareResults.value[0].id}`, 'GET')
    }
    hideLoading()
  } catch (e) {
    hideLoading()
  }
}

const deleteScheme = (id) => {
  showModal('确认删除', '确定要删除这个方案吗？', async () => {
    try {
      await request(`/scheme/${id}`, 'DELETE')
      loadSchemes()
      selectedIds.value = []
      compareResults.value = []
      showToast('删除成功')
    } catch (e) {}
  })
}

onMounted(() => {
  loadSchemes()
})
</script>

<style scoped>
.scheme-item {
  border-bottom: 1px solid #EDF2F7;
  padding: 10px 0;
}

.scheme-item:last-child {
  border-bottom: none;
}

.scheme-header {
  display: flex;
  align-items: center;
  gap: 10px;
}

.scheme-info {
  flex: 1;
}

.scheme-name {
  font-size: 15px;
  font-weight: 600;
  color: #2D3748;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.scheme-desc {
  font-size: 12px;
  color: #718096;
}

.scheme-amount {
  text-align: right;
}

.amount-value {
  font-size: 16px;
  font-weight: 700;
  color: #2B6CB0;
}

.amount-unit {
  font-size: 12px;
  color: #718096;
}

.pie-item {
  margin-bottom: 15px;
}

.pie-label {
  font-size: 13px;
  color: #2D3748;
  margin-bottom: 6px;
}

.pie-bar {
  height: 12px;
  display: flex;
  border-radius: 6px;
  overflow: hidden;
  margin-bottom: 4px;
}

.pie-principal {
  background: linear-gradient(90deg, #2B6CB0, #3182CE);
}

.pie-interest {
  background: linear-gradient(90deg, #F6AD55, #ED8936);
}

.pie-legend {
  display: flex;
  justify-content: space-between;
  font-size: 11px;
}

.legend-principal {
  color: #2B6CB0;
}

.legend-interest {
  color: #ED8936;
}

.chart-container {
  padding: 10px 0;
}

.chart-header {
  display: flex;
  gap: 15px;
  margin-bottom: 10px;
  font-size: 12px;
}

.chart-scroll {
  width: 100%;
  overflow-x: auto;
  white-space: nowrap;
}

.chart-bars {
  display: flex;
  gap: 4px;
  align-items: flex-end;
}

.bar-group {
  display: flex;
  flex-direction: column;
  align-items: center;
  width: 20px;
}

.bar-wrapper {
  width: 16px;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
}

.bar-principal {
  width: 100%;
  background: #2B6CB0;
}

.bar-interest {
  width: 100%;
  background: #ED8936;
}

.bar-label {
  font-size: 9px;
  color: #A0AEC0;
  margin-top: 2px;
}
</style>
