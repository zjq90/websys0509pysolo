<template>
  <div class="page-container">
    <div class="page-header">
      <div class="page-title">统计分析</div>
    </div>
    
    <el-tabs v-model="activeTab">
      <el-tab-pane label="总体统计" name="overview">
        <div class="card">
          <div class="filter-bar">
            <el-select
              v-model="filterParams.department"
              placeholder="选择科室"
              clearable
              style="width: 200px"
            >
              <el-option
                v-for="dept in departments"
                :key="dept"
                :label="dept"
                :value="dept"
              />
            </el-select>
            
            <el-button type="primary" @click="loadOverview">
              <el-icon><Search /></el-icon>
              查询
            </el-button>
          </div>
          
          <el-row :gutter="20" class="stats-row">
            <el-col :span="6">
              <div class="stats-card card">
                <div class="number" style="color: #409eff">{{ overview.total_achievements }}</div>
                <div class="label">成果总数</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stats-card card">
                <div class="number" style="color: #67c23a">{{ overview.approved_count }}</div>
                <div class="label">已通过</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stats-card card">
                <div class="number" style="color: #e6a23c">{{ overview.pending_count }}</div>
                <div class="label">待审批</div>
              </div>
            </el-col>
            <el-col :span="6">
              <div class="stats-card card">
                <div class="number" style="color: #f56c6c">{{ overview.rejected_count }}</div>
                <div class="label">已拒绝</div>
              </div>
            </el-col>
          </el-row>
          
          <el-row :gutter="20" class="chart-row">
            <el-col :span="12">
              <div class="card">
                <div class="chart-title">成果类型分布</div>
                <div ref="typeChartRef" class="chart-container"></div>
              </div>
            </el-col>
            <el-col :span="12">
              <div class="card">
                <div class="chart-title">科室分布</div>
                <div ref="deptChartRef" class="chart-container"></div>
              </div>
            </el-col>
          </el-row>
        </div>
      </el-tab-pane>
      
      <el-tab-pane label="按科室统计" name="department">
        <div class="card">
          <el-table :data="departmentStats" v-loading="departmentLoading" stripe>
            <el-table-column prop="department" label="科室" width="200" />
            <el-table-column prop="total" label="成果总数" width="120" />
            <el-table-column label="成果类型分布" min-width="300">
              <template #default="{ row }">
                <div class="type-distribution">
                  <span
                    v-for="item in row.by_type"
                    :key="item.name"
                    class="type-tag"
                  >
                    {{ item.name }}: {{ item.count }} ({{ item.percentage }}%)
                  </span>
                </div>
              </template>
            </el-table-column>
            <el-table-column label="人员分布" min-width="300">
              <template #default="{ row }">
                <div class="type-distribution">
                  <span
                    v-for="item in row.by_person"
                    :key="item.name"
                    class="type-tag"
                  >
                    {{ item.name }}: {{ item.count }} ({{ item.percentage }}%)
                  </span>
                </div>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-tab-pane>
      
      <el-tab-pane label="按人员统计" name="person">
        <div class="card">
          <div class="filter-bar">
            <el-select
              v-model="personFilter.department"
              placeholder="选择科室"
              clearable
              style="width: 200px"
              @change="loadPersonStats"
            >
              <el-option
                v-for="dept in departments"
                :key="dept"
                :label="dept"
                :value="dept"
              />
            </el-select>
          </div>
          
          <el-table :data="personStats" v-loading="personLoading" stripe>
            <el-table-column prop="user_name" label="姓名" width="150" />
            <el-table-column prop="department" label="科室" width="200" />
            <el-table-column prop="total" label="成果总数" width="120" />
            <el-table-column label="成果类型分布" min-width="400">
              <template #default="{ row }">
                <div class="type-distribution">
                  <span
                    v-for="item in row.by_type"
                    :key="item.name"
                    class="type-tag"
                  >
                    {{ item.name }}: {{ item.count }} ({{ item.percentage }}%)
                  </span>
                </div>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="120">
              <template #default="{ row }">
                <el-button type="primary" link @click="viewPersonDetail(row)">
                  查看详情
                </el-button>
              </template>
            </el-table-column>
          </el-table>
        </div>
      </el-tab-pane>
    </el-tabs>
    
    <el-dialog
      v-model="personDetailVisible"
      title="个人成果详情"
      width="600px"
    >
      <div v-if="selectedPerson">
        <el-descriptions :column="2" border>
          <el-descriptions-item label="姓名">
            {{ selectedPerson.user_name }}
          </el-descriptions-item>
          <el-descriptions-item label="科室">
            {{ selectedPerson.department }}
          </el-descriptions-item>
          <el-descriptions-item label="成果总数">
            {{ selectedPerson.total }}
          </el-descriptions-item>
        </el-descriptions>
        
        <el-divider />
        
        <h4>成果类型分布</h4>
        <div ref="personChartRef" class="chart-container" style="height: 300px;"></div>
      </div>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, nextTick, watch } from 'vue'
import * as echarts from 'echarts'
import { statisticsApi } from '@/api'

const activeTab = ref('overview')
const departments = ref([])

const filterParams = reactive({
  department: ''
})

const personFilter = reactive({
  department: ''
})

const overview = ref({
  total_achievements: 0,
  approved_count: 0,
  pending_count: 0,
  rejected_count: 0,
  by_department: [],
  by_type: []
})

const departmentStats = ref([])
const personStats = ref([])
const departmentLoading = ref(false)
const personLoading = ref(false)

const typeChartRef = ref(null)
const deptChartRef = ref(null)
const personChartRef = ref(null)

const personDetailVisible = ref(false)
const selectedPerson = ref(null)

let typeChart = null
let deptChart = null
let personChart = null

async function loadDepartments() {
  try {
    departments.value = await statisticsApi.getDepartments()
  } catch (error) {
    console.error('Load departments error:', error)
  }
}

async function loadOverview() {
  try {
    const params = filterParams.department ? { department: filterParams.department } : {}
    overview.value = await statisticsApi.getOverview(params)
    
    await nextTick()
    initTypeChart()
    initDeptChart()
  } catch (error) {
    console.error('Load overview error:', error)
  }
}

async function loadDepartmentStats() {
  departmentLoading.value = true
  try {
    departmentStats.value = await statisticsApi.getByDepartment()
  } catch (error) {
    console.error('Load department stats error:', error)
  } finally {
    departmentLoading.value = false
  }
}

async function loadPersonStats() {
  personLoading.value = true
  try {
    const params = personFilter.department ? { department: personFilter.department } : {}
    personStats.value = await statisticsApi.getByPerson(params)
  } catch (error) {
    console.error('Load person stats error:', error)
  } finally {
    personLoading.value = false
  }
}

function initTypeChart() {
  if (!typeChartRef.value) return
  
  if (typeChart) {
    typeChart.dispose()
  }
  
  typeChart = echarts.init(typeChartRef.value)
  
  const data = overview.value.by_type.map(item => ({
    name: item.name,
    value: item.count
  }))
  
  const option = {
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left'
    },
    series: [
      {
        type: 'pie',
        radius: ['40%', '70%'],
        center: ['60%', '50%'],
        itemStyle: {
          borderRadius: 10,
          borderColor: '#fff',
          borderWidth: 2
        },
        label: {
          show: true,
          formatter: '{b}\n{d}%'
        },
        data: data
      }
    ]
  }
  
  typeChart.setOption(option)
}

function initDeptChart() {
  if (!deptChartRef.value) return
  
  if (deptChart) {
    deptChart.dispose()
  }
  
  deptChart = echarts.init(deptChartRef.value)
  
  const data = overview.value.by_department
  
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(item => item.name)
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        type: 'bar',
        data: data.map(item => item.count),
        itemStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: '#83bff6' },
            { offset: 1, color: '#188df0' }
          ])
        },
        label: {
          show: true,
          position: 'top',
          formatter: '{c}'
        }
      }
    ]
  }
  
  deptChart.setOption(option)
}

function initPersonChart() {
  if (!personChartRef.value || !selectedPerson.value) return
  
  if (personChart) {
    personChart.dispose()
  }
  
  personChart = echarts.init(personChartRef.value)
  
  const data = selectedPerson.value.by_type
  
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: data.map(item => item.name)
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        type: 'bar',
        data: data.map(item => item.count),
        itemStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: '#67c23a' },
            { offset: 1, color: '#85ce61' }
          ])
        },
        label: {
          show: true,
          position: 'top',
          formatter: '{c}'
        }
      }
    ]
  }
  
  personChart.setOption(option)
}

function viewPersonDetail(row) {
  selectedPerson.value = row
  personDetailVisible.value = true
  nextTick(() => {
    initPersonChart()
  })
}

watch(activeTab, (newVal) => {
  if (newVal === 'department') {
    loadDepartmentStats()
  } else if (newVal === 'person') {
    loadPersonStats()
  }
})

onMounted(() => {
  loadDepartments()
  loadOverview()
})

window.addEventListener('resize', () => {
  typeChart?.resize()
  deptChart?.resize()
  personChart?.resize()
})
</script>

<style scoped lang="scss">
.filter-bar {
  display: flex;
  gap: 10px;
  margin-bottom: 20px;
  align-items: center;
}

.stats-row {
  margin-bottom: 20px;
}

.chart-row {
  margin-top: 20px;
}

.chart-title {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 15px;
}

.type-distribution {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.type-tag {
  display: inline-block;
  padding: 4px 10px;
  background-color: #ecf5ff;
  color: #409eff;
  border-radius: 4px;
  font-size: 12px;
}
</style>
