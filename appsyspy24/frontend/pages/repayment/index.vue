<template>
  <div class="page-container">
    <div class="card">
      <div class="card-title">选择贷款方案</div>
      <select v-model="selectedSchemeId" @change="onSchemeChange">
        <option :value="0">请选择方案</option>
        <option v-for="s in schemes" :key="s.id" :value="s.id">{{ s.name }}</option>
      </select>
    </div>

    <div v-if="currentScheme" class="card">
      <div class="card-title">还款进度</div>
      <div class="progress-container">
        <div class="progress-bar">
          <div class="progress-fill" :style="{ width: progress.progress_percent + '%' }"></div>
        </div>
        <div class="progress-text">{{ progress.progress_percent.toFixed(1) }}%</div>
      </div>
      
      <div class="form-item">
        <span class="form-label">已还期数</span>
        <span class="form-value">{{ progress.paid_periods }} / {{ progress.total_periods }}期</span>
      </div>
      <div class="form-item">
        <span class="form-label">已还本金</span>
        <span class="form-value">¥{{ formatMoney(progress.paid_principal) }}</span>
      </div>
      <div class="form-item">
        <span class="form-label">已还利息</span>
        <span class="form-value">¥{{ formatMoney(progress.paid_interest) }}</span>
      </div>
      <div class="form-item">
        <span class="form-label">剩余本金</span>
        <span class="form-value">¥{{ formatMoney(progress.remaining_principal) }}</span>
      </div>
    </div>

    <div v-if="currentScheme" class="card">
      <div class="card-title">操作</div>
      <div class="chip-group">
        <div class="chip" @click="setReminder">设置还款提醒</div>
        <div class="chip" @click="showRecordModal = true">添加还款记录</div>
        <div class="chip" @click="loadCalendar">刷新日历</div>
      </div>
    </div>

    <div v-if="currentScheme" class="card">
      <div class="card-title">还款提醒</div>
      <div v-if="reminders.length === 0" class="empty-state">
        <div class="empty-state-text">暂无提醒</div>
      </div>
      <div v-for="r in reminders.slice(0, 5)" :key="r.id" class="reminder-item">
        <div class="reminder-date">
          <span class="reminder-day">{{ r.due_date.split('-')[2] }}</span>
          <span class="reminder-month">{{ r.due_date.split('-')[1] }}月</span>
        </div>
        <div class="reminder-info">
          <span class="reminder-amount">¥{{ formatMoney(r.amount) }}</span>
          <span class="reminder-tag" :class="r.is_sent ? 'tag tag-green' : 'tag tag-orange'">
            {{ r.is_sent ? '已提醒' : '待提醒' }}
          </span>
        </div>
      </div>
    </div>

    <div v-if="currentScheme" class="card">
      <div class="card-title">还款日历 ({{ currentYear }}年)</div>
      <div class="month-tabs">
        <div 
          v-for="m in 12" 
          :key="m" 
          class="month-tab" 
          :class="{ active: currentMonth === m }"
          @click="currentMonth = m; loadCalendar()"
        >
          {{ m }}月
        </div>
      </div>
      
      <div class="calendar-grid">
        <div class="calendar-header">
          <span v-for="day in weekDays" :key="day" class="day-header">{{ day }}</span>
        </div>
        <div class="calendar-body">
          <div 
            v-for="(day, index) in calendarDays" 
            :key="index" 
            class="day-cell"
            :class="{ 
              'empty': !day.date,
              'today': day.isToday,
              'has-event': day.hasEvent 
            }"
          >
            <span class="day-num">{{ day.num }}</span>
            <span v-if="day.amount" class="day-amount">¥{{ day.amount }}</span>
          </div>
        </div>
      </div>
    </div>

    <div v-if="currentScheme" class="card">
      <div class="card-title">实际还款记录</div>
      <div v-if="actualRecords.length === 0" class="empty-state">
        <div class="empty-state-text">暂无还款记录</div>
      </div>
      <div style="max-height: 250px; overflow-y: auto;">
        <div v-for="r in actualRecords" :key="r.id" class="record-item">
          <div class="record-left">
            <div class="record-date">第{{ r.period }}期</div>
            <div class="record-sub">{{ r.pay_date }}</div>
          </div>
          <div class="record-right">
            <div class="record-amount">¥{{ formatMoney(r.actual_amount) }}</div>
            <div class="record-sub">本金{{ formatMoney(r.actual_principal) }} + 利息{{ formatMoney(r.actual_interest) }}</div>
          </div>
        </div>
      </div>
    </div>

    <div v-if="showRecordModal" class="modal-mask" @click="showRecordModal = false">
      <div class="modal-content" @click.stop>
        <div class="modal-title">添加还款记录</div>
        
        <div class="form-item">
          <span class="form-label">期数</span>
          <input class="form-input" type="number" v-model="recordForm.period" />
        </div>
        
        <div class="form-item">
          <span class="form-label">还款金额</span>
          <input class="form-input" type="number" step="0.01" v-model="recordForm.amount" />
        </div>
        
        <div class="form-item">
          <span class="form-label">本金</span>
          <input class="form-input" type="number" step="0.01" v-model="recordForm.principal" />
        </div>
        
        <div class="form-item">
          <span class="form-label">利息</span>
          <input class="form-input" type="number" step="0.01" v-model="recordForm.interest" />
        </div>
        
        <div class="form-item">
          <span class="form-label">备注</span>
          <input class="form-input" type="text" v-model="recordForm.note" />
        </div>
        
        <div class="btn-primary" @click="submitRecord">确认添加</div>
        <div class="btn-secondary" @click="showRecordModal = false">取消</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { request, formatMoney, showToast, showLoading, hideLoading } from '../../utils/api.js'

const schemes = ref([])
const currentScheme = ref(null)
const selectedSchemeId = ref(0)
const progress = ref({
  progress_percent: 0,
  paid_periods: 0,
  total_periods: 0,
  paid_principal: 0,
  paid_interest: 0,
  remaining_principal: 0
})
const reminders = ref([])
const calendar = ref([])
const actualRecords = ref([])
const showRecordModal = ref(false)
const currentYear = ref(new Date().getFullYear())
const currentMonth = ref(new Date().getMonth() + 1)
const weekDays = ['日', '一', '二', '三', '四', '五', '六']
const calendarDays = ref([])
const recordForm = ref({
  period: 1,
  amount: '',
  principal: '',
  interest: '',
  note: ''
})

const loadSchemes = async () => {
  try {
    schemes.value = await request('/scheme/', 'GET')
  } catch (e) {
    console.log(e)
  }
}

const onSchemeChange = () => {
  currentScheme.value = schemes.value.find(s => s.id === parseInt(selectedSchemeId.value))
  if (currentScheme.value) {
    loadAllData()
  }
}

const loadAllData = () => {
  loadProgress()
  loadReminders()
  loadActualRecords()
  loadCalendar()
}

const loadProgress = async () => {
  if (!currentScheme.value) return
  try {
    progress.value = await request(`/repayment/progress/${currentScheme.value.id}`, 'GET')
  } catch (e) {}
}

const loadReminders = async () => {
  if (!currentScheme.value) return
  try {
    reminders.value = await request(`/repayment/reminders/${currentScheme.value.id}`, 'GET')
  } catch (e) {}
}

const setReminder = async () => {
  if (!currentScheme.value) return
  try {
    await request('/repayment/reminders', 'POST', {
      scheme_id: currentScheme.value.id,
      days_before: 3
    })
    loadReminders()
    showToast('提醒设置成功')
  } catch (e) {}
}

const loadActualRecords = async () => {
  if (!currentScheme.value) return
  try {
    actualRecords.value = await request(`/repayment/actual/${currentScheme.value.id}`, 'GET')
  } catch (e) {}
}

const loadCalendar = async () => {
  if (!currentScheme.value) return
  try {
    const data = await request(`/repayment/calendar/${currentScheme.value.id}/${currentYear.value}`, 'GET')
    calendar.value = data.calendar || []
    generateCalendarDays()
  } catch (e) {}
}

const generateCalendarDays = () => {
  const year = currentYear.value
  const month = currentMonth.value
  const firstDay = new Date(year, month - 1, 1).getDay()
  const daysInMonth = new Date(year, month, 0).getDate()
  const today = new Date()
  const isThisMonth = today.getFullYear() === year && today.getMonth() + 1 === month
  
  const days = []
  for (let i = 0; i < firstDay; i++) {
    days.push({ date: null, num: '' })
  }
  
  for (let i = 1; i <= daysInMonth; i++) {
    const dateStr = `${year}-${String(month).padStart(2, '0')}-${String(i).padStart(2, '0')}`
    const event = calendar.value.find(c => c.due_date === dateStr)
    days.push({
      date: dateStr,
      num: i,
      isToday: isThisMonth && today.getDate() === i,
      hasEvent: !!event,
      amount: event ? formatMoney(event.total_payment) : null
    })
  }
  
  const totalDays = Math.ceil(days.length / 7) * 7
  for (let i = days.length; i < totalDays; i++) {
    days.push({ date: null, num: '' })
  }
  
  calendarDays.value = days
}

const submitRecord = async () => {
  if (!currentScheme.value) return
  try {
    await request('/repayment/actual', 'POST', {
      scheme_id: currentScheme.value.id,
      period: parseInt(recordForm.value.period),
      actual_amount: parseFloat(recordForm.value.amount),
      actual_principal: parseFloat(recordForm.value.principal),
      actual_interest: parseFloat(recordForm.value.interest),
      note: recordForm.value.note
    })
    showRecordModal.value = false
    loadAllData()
    showToast('添加成功')
  } catch (e) {
    showToast('添加失败')
  }
}

onMounted(() => {
  loadSchemes()
})
</script>

<style scoped>
.progress-container {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 12px;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #EDF2F7;
  border-radius: 4px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #2B6CB0, #3182CE);
  border-radius: 4px;
  transition: width 0.3s;
}

.progress-text {
  font-size: 14px;
  font-weight: 600;
  color: #2B6CB0;
}

.reminder-item {
  display: flex;
  align-items: center;
  padding: 10px 0;
  border-bottom: 1px solid #EDF2F7;
  gap: 15px;
}

.reminder-item:last-child {
  border-bottom: none;
}

.reminder-date {
  width: 50px;
  text-align: center;
}

.reminder-day {
  display: block;
  font-size: 18px;
  font-weight: 700;
  color: #2D3748;
}

.reminder-month {
  display: block;
  font-size: 11px;
  color: #718096;
}

.reminder-info {
  flex: 1;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.reminder-amount {
  font-size: 15px;
  font-weight: 600;
  color: #2B6CB0;
}

select {
  width: 100%;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #E2E8F0;
  background: #FFFFFF;
  font-size: 14px;
  color: #2D3748;
  outline: none;
}
</style>
