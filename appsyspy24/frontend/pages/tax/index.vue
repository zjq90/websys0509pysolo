<template>
  <div class="page-container">
    <div class="card">
      <div class="card-title">房屋信息</div>
      
      <div class="form-item">
        <span class="form-label">房屋总价</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.housePrice" 
          placeholder="请输入房屋总价(万元)"
        />
        <span>万</span>
      </div>
      
      <div class="form-item">
        <span class="form-label">建筑面积</span>
        <input 
          class="form-input" 
          type="number" 
          step="0.01"
          v-model="form.houseArea" 
          placeholder="请输入建筑面积(㎡)"
        />
        <span>㎡</span>
      </div>
      
      <div class="form-item">
        <span class="form-label">是否首套房</span>
        <label class="switch-label">
          <input type="checkbox" :checked="form.isFirstHome" @change="form.isFirstHome = $event.target.checked" />
          <span class="switch-slider"></span>
        </label>
      </div>
      
      <div class="form-item">
        <span class="form-label">城市级别</span>
        <select v-model="form.cityType">
          <option v-for="city in cityOptions" :key="city.value" :value="city.value">{{ city.label }}</option>
        </select>
      </div>
    </div>

    <div class="btn-primary" @click="calculate">
      开始估算
    </div>

    <div v-if="result" class="card">
      <div class="card-title">税费估算结果</div>
      
      <div class="result-highlight">
        <div class="result-item">
          <div class="result-value">¥{{ formatMoney(result.total_tax) }}</div>
          <div class="result-label">税费合计</div>
        </div>
      </div>

      <div class="divider"></div>
      
      <div class="tax-detail">
        <div class="tax-item">
          <div class="tax-name">契税</div>
          <div class="tax-info">
            <span class="tax-rate">税率 {{ (result.deed_tax_rate * 100).toFixed(1) }}%</span>
            <span class="tax-amount">¥{{ formatMoney(result.deed_tax) }}</span>
          </div>
        </div>
        
        <div class="tax-item">
          <div class="tax-name">房屋维修基金</div>
          <div class="tax-info">
            <span class="tax-rate">税率 {{ (result.maintenance_fund_rate * 100).toFixed(1) }}%</span>
            <span class="tax-amount">¥{{ formatMoney(result.maintenance_fund) }}</span>
          </div>
        </div>
        
        <div class="tax-item">
          <div class="tax-name">其他税费</div>
          <div class="tax-info">
            <span class="tax-rate">印花税+公证费+登记费</span>
            <span class="tax-amount">¥{{ formatMoney(result.other_tax) }}</span>
          </div>
        </div>
      </div>

      <div class="divider"></div>
      
      <div class="form-item">
        <span class="form-label">房屋总价</span>
        <span class="form-value">¥{{ formatMoney(result.house_price * 10000) }}</span>
      </div>
      <div class="form-item">
        <span class="form-label">税费占比</span>
        <span class="form-value">{{ ((result.total_tax / (result.house_price * 10000)) * 100).toFixed(2) }}%</span>
      </div>
    </div>

    <div class="card">
      <div class="card-title">历史记录</div>
      <div v-if="history.length === 0" class="empty-state">
        <div class="empty-state-text">暂无历史记录</div>
      </div>
      <div v-for="item in history" :key="item.id" class="history-item">
        <div class="history-left">
          <div class="history-price">{{ item.house_price }}万</div>
          <div class="history-area">{{ item.house_area }}㎡ · {{ item.is_first_home ? '首套' : '二套' }}</div>
        </div>
        <div class="history-right">
          <div class="history-total">¥{{ formatMoney(item.total_tax) }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { request, formatMoney, showToast, showLoading, hideLoading } from '../../utils/api.js'

const form = ref({
  housePrice: 200,
  houseArea: 100,
  isFirstHome: true,
  cityType: '1'
})

const cityOptions = ref([
  { label: '一线城市', value: '1' },
  { label: '二线城市', value: '2' },
  { label: '三线城市', value: '3' }
])

const result = ref(null)
const history = ref([])

const calculate = async () => {
  try {
    showLoading('计算中...')
    result.value = await request('/tax/estimate', 'POST', {
      house_price: form.value.housePrice * 10000,
      house_area: parseFloat(form.value.houseArea),
      is_first_home: form.value.isFirstHome,
      city_type: form.value.cityType
    })
    hideLoading()
    loadHistory()
  } catch (e) {
    hideLoading()
    showToast('计算失败')
  }
}

const loadHistory = async () => {
  try {
    history.value = await request('/tax/history', 'GET')
  } catch (e) {}
}

onMounted(() => {
  loadHistory()
})
</script>

<style scoped>
.tax-detail {
  padding: 5px 0;
}

.tax-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #EDF2F7;
}

.tax-item:last-child {
  border-bottom: none;
}

.tax-name {
  font-size: 14px;
  color: #2D3748;
  font-weight: 500;
}

.tax-info {
  text-align: right;
}

.tax-rate {
  display: block;
  font-size: 11px;
  color: #718096;
  margin-bottom: 2px;
}

.tax-amount {
  font-size: 14px;
  font-weight: 600;
  color: #2B6CB0;
}

.history-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #EDF2F7;
}

.history-item:last-child {
  border-bottom: none;
}

.history-left {
  text-align: left;
}

.history-price {
  font-size: 14px;
  font-weight: 600;
  color: #2D3748;
  margin-bottom: 2px;
}

.history-area {
  font-size: 11px;
  color: #718096;
}

.history-right {
  text-align: right;
}

.history-total {
  font-size: 14px;
  font-weight: 600;
  color: #2B6CB0;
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
</style>
