<template>
  <div class="page-container">
    <div class="card">
      <div class="card-title">贷款类型</div>
      <div class="chip-group">
        <div 
          v-for="item in loanTypeOptions" 
          :key="item.value" 
          class="chip" 
          :class="{ active: form.loanType === item.value }"
          @click="form.loanType = item.value"
        >
          {{ item.label }}
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">还款方式</div>
      <div class="chip-group">
        <div 
          v-for="item in methodOptions" 
          :key="item.value" 
          class="chip" 
          :class="{ active: form.method === item.value }"
          @click="form.method = item.value"
        >
          {{ item.label }}
        </div>
      </div>
    </div>

    <div class="card">
      <div class="card-title">基本信息</div>
      
      <div class="form-item">
        <span class="form-label">贷款总额</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.totalAmount" 
          placeholder="请输入贷款总额(万元)"
        />
        <span>万</span>
      </div>

      <div class="form-item">
        <span class="form-label">贷款年限</span>
        <span class="picker-value" @click="showYearPicker = !showYearPicker">
          {{ form.loanYears }}年
        </span>
      </div>

      <div class="slider-container">
        <input 
          type="range"
          :value="form.loanYears" 
          :min="1" 
          :max="30" 
          :step="1" 
          @input="onYearChange"
          class="slider-input"
        />
        <div class="slider-label">
          <span>1年</span>
          <span>{{ form.loanYears }}年</span>
          <span>30年</span>
        </div>
      </div>

      <div class="form-item">
        <span class="form-label">年利率</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.annualRate" 
          placeholder="请输入年利率"
        />
        <span>%</span>
      </div>

      <div class="form-item" v-if="form.loanType === 'combination'">
        <span class="form-label">商贷金额</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.commercialAmount" 
          placeholder="请输入商贷金额(万元)"
        />
        <span>万</span>
      </div>

      <div class="form-item" v-if="form.loanType === 'combination'">
        <span class="form-label">商贷利率</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.commercialRate" 
          placeholder="请输入商贷利率"
        />
        <span>%</span>
      </div>

      <div class="form-item" v-if="form.loanType === 'combination'">
        <span class="form-label">公积金额</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.fundAmount" 
          placeholder="请输入公积金额(万元)"
        />
        <span>万</span>
      </div>

      <div class="form-item" v-if="form.loanType === 'combination'">
        <span class="form-label">公积金利率</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.fundRate" 
          placeholder="请输入公积金利率"
        />
        <span>%</span>
      </div>
    </div>

    <div class="btn-primary" @click="calculate">
      开始计算
    </div>

    <div v-if="result" class="card">
      <div class="card-title">计算结果</div>
      
      <div class="result-highlight">
        <div class="result-item">
          <div class="result-value">¥{{ formatMoney(result.monthly_payment) }}</div>
          <div class="result-label">月供</div>
        </div>
        <div class="result-item">
          <div class="result-value">¥{{ formatMoney(result.total_interest) }}</div>
          <div class="result-label">总利息</div>
        </div>
      </div>

      <div class="divider"></div>

      <div class="form-item">
        <span class="form-label">贷款总额</span>
        <span class="form-value">¥{{ formatMoney(form.totalAmount * 10000) }}</span>
      </div>
      <div class="form-item">
        <span class="form-label">还款总额</span>
        <span class="form-value">¥{{ formatMoney(result.total_payment) }}</span>
      </div>
      <div class="form-item">
        <span class="form-label">利息占比</span>
        <span class="form-value">{{ ((result.total_interest / result.total_payment) * 100).toFixed(2) }}%</span>
      </div>
    </div>

    <div v-if="result" class="card">
      <div class="card-title">操作</div>
      <div class="chip-group">
        <div class="chip" @click="saveScheme">保存方案</div>
        <div class="chip" @click="showPrepay = !showPrepay">提前还款模拟</div>
        <div class="chip" @click="showRateAdjust = !showRateAdjust">利率调整模拟</div>
        <div class="chip" @click="showSchedule = !showSchedule">查看还款明细</div>
      </div>
    </div>

    <div v-if="showSchedule && result" class="card">
      <div class="card-title">还款明细（前12期）</div>
      <div class="scroll-table">
        <table>
          <thead>
            <tr>
              <th>期数</th>
              <th>月供</th>
              <th>本金</th>
              <th>利息</th>
              <th>剩余本金</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="item in result.schedule.slice(0, 12)" :key="item.period">
              <td>{{ item.period }}</td>
              <td>{{ formatMoney(item.total_payment) }}</td>
              <td>{{ formatMoney(item.principal) }}</td>
              <td>{{ formatMoney(item.interest) }}</td>
              <td>{{ formatMoney(item.remaining_principal) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showPrepay" class="card">
      <div class="card-title">提前还款模拟</div>
      <div class="form-item">
        <span class="form-label">当前期数</span>
        <input class="form-input" type="number" v-model="prepayForm.period" />
        <span>期</span>
      </div>
      <div class="form-item">
        <span class="form-label">提前还款</span>
        <input class="form-input" type="number" step="0.01" v-model="prepayForm.amount" />
        <span>万</span>
      </div>
      <div class="form-item">
        <span class="form-label">缩短年限</span>
        <label class="switch-label">
          <input type="checkbox" :checked="prepayForm.shorten" @change="prepayForm.shorten = $event.target.checked" />
          <span class="switch-slider"></span>
        </label>
      </div>
      <div class="btn-secondary" @click="calcPrepay">计算提前还款</div>
      
      <div v-if="prepayResult" class="section-title">
        <span class="tag tag-green">节省利息: ¥{{ formatMoney(prepayResult.saved_interest) }}</span>
        <span class="tag tag-blue" v-if="prepayResult.shorten_term">缩短{{ prepayResult.saved_months }}个月</span>
      </div>
    </div>

    <div v-if="showRateAdjust" class="card">
      <div class="card-title">利率调整模拟</div>
      <div class="form-item">
        <span class="form-label">当前期数</span>
        <input class="form-input" type="number" v-model="rateForm.period" />
        <span>期</span>
      </div>
      <div class="form-item">
        <span class="form-label">新利率</span>
        <input class="form-input" type="number" step="0.01" v-model="rateForm.newRate" />
        <span>%</span>
      </div>
      <div class="btn-secondary" @click="calcRateAdjust">计算利率调整</div>
      
      <div v-if="rateResult" class="section-title">
        <span class="tag" :class="rateResult.payment_diff > 0 ? 'tag-red' : 'tag-green'">
          月供变化: {{ rateResult.payment_diff > 0 ? '+' : '' }}¥{{ formatMoney(rateResult.payment_diff) }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { request, formatMoney, showToast, showLoading, hideLoading } from '../../utils/api.js'

const showYearPicker = ref(false)
const showSchedule = ref(false)
const showPrepay = ref(false)
const showRateAdjust = ref(false)
const result = ref(null)
const prepayResult = ref(null)
const rateResult = ref(null)

const loanTypeOptions = ref([
  { label: '商业贷款', value: 'commercial' },
  { label: '公积金贷款', value: 'fund' },
  { label: '组合贷款', value: 'combination' }
])

const methodOptions = ref([
  { label: '等额本息', value: 'equal_installment' },
  { label: '等额本金', value: 'equal_principal' }
])

const form = ref({
  loanType: 'commercial',
  method: 'equal_installment',
  totalAmount: 100,
  loanYears: 30,
  annualRate: 3.5,
  commercialAmount: 60,
  commercialRate: 3.5,
  fundAmount: 40,
  fundRate: 3.325
})

const prepayForm = ref({
  period: 12,
  amount: 20,
  shorten: true
})

const rateForm = ref({
  period: 12,
  newRate: 3.3
})

const loadLatestRates = async () => {
  try {
    const data = await request('/lpr/latest', 'GET')
    if (data['5y']) {
      form.value.annualRate = data['5y']
      form.value.commercialRate = data['5y']
    }
    if (data['fund_5_plus']) {
      form.value.fundRate = data['fund_5_plus']
    }
  } catch (e) {
    console.log('加载LPR失败', e)
  }
}

const onYearChange = (e) => {
  form.value.loanYears = parseInt(e.target.value)
}

const calculate = async () => {
  try {
    showLoading('计算中...')
    
    const body = {
      loan_type: form.value.loanType,
      repayment_method: form.value.method,
      loan_years: form.value.loanYears,
      annual_rate: form.value.annualRate / 100
    }
    
    if (form.value.loanType === 'combination') {
      body.total_amount = (form.value.commercialAmount + form.value.fundAmount) * 10000
      body.commercial_amount = form.value.commercialAmount * 10000
      body.fund_amount = form.value.fundAmount * 10000
      body.commercial_rate = form.value.commercialRate / 100
      body.fund_rate = form.value.fundRate / 100
    } else {
      body.total_amount = form.value.totalAmount * 10000
    }
    
    result.value = await request('/loan/calculate', 'POST', body)
    hideLoading()
  } catch (e) {
    hideLoading()
    showToast('计算失败', 'none')
  }
}

const calcPrepay = async () => {
  if (!result.value) return
  
  try {
    const body = {
      total_amount: form.value.totalAmount * 10000,
      annual_rate: form.value.annualRate / 100,
      loan_years: form.value.loanYears,
      repayment_method: form.value.method,
      current_period: prepayForm.value.period,
      prepay_amount: prepayForm.value.amount * 10000,
      shorten_term: prepayForm.value.shorten,
      remaining_principal: result.value.schedule[prepayForm.value.period - 1]?.remaining_principal || 0
    }
    
    prepayResult.value = await request('/loan/prepayment', 'POST', body)
  } catch (e) {
    showToast('计算失败', 'none')
  }
}

const calcRateAdjust = async () => {
  if (!result.value) return
  
  try {
    const body = {
      total_amount: form.value.totalAmount * 10000,
      old_rate: form.value.annualRate / 100,
      new_rate: rateForm.value.newRate / 100,
      total_months: form.value.loanYears * 12,
      repayment_method: form.value.method,
      current_period: rateForm.value.period,
      remaining_principal: result.value.schedule[rateForm.value.period - 1]?.remaining_principal || 0
    }
    
    rateResult.value = await request('/loan/rate_adjust', 'POST', body)
  } catch (e) {
    showToast('计算失败', 'none')
  }
}

const saveScheme = async () => {
  try {
    const body = {
      name: `方案-${new Date().toLocaleDateString()}`,
      loan_type: form.value.loanType,
      repayment_method: form.value.method,
      repayment_cycle: 'monthly',
      total_amount: form.value.totalAmount * 10000,
      commercial_amount: form.value.commercialAmount * 10000,
      fund_amount: form.value.fundAmount * 10000,
      commercial_rate: form.value.commercialRate,
      fund_rate: form.value.fundRate,
      loan_years: form.value.loanYears,
      start_date: new Date().toISOString().split('T')[0]
    }
    
    await request('/scheme/', 'POST', body)
    showToast('方案保存成功')
  } catch (e) {
    showToast('保存失败', 'none')
  }
}

onMounted(() => {
  loadLatestRates()
})
</script>

<style scoped>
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
</style>
