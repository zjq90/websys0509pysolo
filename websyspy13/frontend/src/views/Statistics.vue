<template>
  <div class="statistics-page">
    <el-row :gutter="20">
      <el-col :span="24">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">博士后名单</span>
              <div style="display:flex;gap:8px">
                <el-select v-model="listFilter.station_type" placeholder="站点类型" clearable style="width:140px" @change="loadList">
                  <el-option label="工作站" value="workstation" /><el-option label="流动站" value="mobile_station" />
                </el-select>
                <el-select v-model="listFilter.station_status" placeholder="在站状态" clearable style="width:140px" @change="loadList">
                  <el-option label="在站" value="in_station" /><el-option label="已出站" value="out_station" />
                  <el-option label="未进站" value="not_entered" /><el-option label="已退站" value="withdrawn" />
                </el-select>
                <el-input v-model="listFilter.keyword" placeholder="搜索" clearable style="width:200px" @clear="loadList">
                  <template #append><el-button @click="loadList"><el-icon><Search /></el-icon></el-button></template>
                </el-input>
                <el-button type="success" @click="handleExport"><el-icon><Download /></el-icon> 导出</el-button>
              </div>
            </div>
          </template>

          <el-table :data="postdocList" border stripe>
            <el-table-column prop="real_name" label="姓名" width="100" />
            <el-table-column prop="employee_no" label="工号" width="120" />
            <el-table-column prop="department" label="科室" width="160" />
            <el-table-column prop="station_type" label="站点类型" width="100">
              <template #default="{ row }">{{ row.station_type === 'workstation' ? '工作站' : row.station_type === 'mobile_station' ? '流动站' : '-' }}</template>
            </el-table-column>
            <el-table-column prop="station_status" label="在站状态" width="100">
              <template #default="{ row }">
                <el-tag :type="statusTagMap[row.station_status]">{{ statusNameMap[row.station_status] || '-' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="gender" label="性别" width="70" />
            <el-table-column prop="discipline" label="学科" width="120" />
            <el-table-column prop="title_level" label="职称等级" width="120" />
            <el-table-column prop="political_status" label="政治面貌" width="110" />
            <el-table-column prop="entry_date" label="进站日期" width="120" />
          </el-table>
          <el-pagination style="margin-top:16px;justify-content:flex-end" v-model:current-page="listPage" v-model:page-size="listPageSize" :total="listTotal" layout="total, prev, pager, next" @change="loadList" />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top:20px">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">多维度分析</span>
              <el-select v-model="dimension" style="width:160px" @change="loadDimensionData">
                <el-option label="在站状态" value="station_status" /><el-option label="科室" value="department" />
                <el-option label="学科" value="discipline" /><el-option label="职称等级" value="title_level" />
                <el-option label="政治面貌" value="political_status" /><el-option label="性别" value="gender" />
              </el-select>
            </div>
          </template>
          <v-chart :option="pieOption" style="height:350px" autoresize />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">多维度分析（条形图）</span>
              <el-button type="success" size="small" @click="handleExportDimension"><el-icon><Download /></el-icon> 导出</el-button>
            </div>
          </template>
          <v-chart :option="barOption" style="height:350px" autoresize />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top:20px">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">时间维度分析</span>
              <el-select v-model="timeRange" style="width:140px" @change="loadTimeData">
                <el-option label="近3年" value="3years" /><el-option label="近5年" value="5years" />
                <el-option label="自定义" value="custom" />
              </el-select>
            </div>
          </template>
          <div v-if="timeRange === 'custom'" style="margin-bottom:12px">
            <el-date-picker v-model="customDateRange" type="daterange" range-separator="至" start-placeholder="开始日期" end-placeholder="结束日期" value-format="YYYY-MM-DD" @change="loadTimeData" />
          </div>
          <v-chart :option="timePieOption" style="height:350px" autoresize />
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>
            <div style="display:flex;justify-content:space-between;align-items:center">
              <span style="font-weight:600">时间维度分析（条形图）</span>
              <el-button type="success" size="small" @click="handleExportTime"><el-icon><Download /></el-icon> 导出</el-button>
            </div>
          </template>
          <v-chart :option="timeBarOption" style="height:350px" autoresize />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { PieChart, BarChart } from 'echarts/charts'
import { TitleComponent, TooltipComponent, LegendComponent, GridComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getPostdocList, getDimensionAnalysis, getTimeAnalysis, exportData } from '../api/statistics'

use([CanvasRenderer, PieChart, BarChart, TitleComponent, TooltipComponent, LegendComponent, GridComponent])

const statusNameMap = { not_entered: '未进站', in_station: '在站', out_station: '已出站', withdrawn: '已退站' }
const statusTagMap = { not_entered: 'info', in_station: 'success', out_station: 'warning', withdrawn: 'danger' }

const postdocList = ref([])
const listPage = ref(1)
const listPageSize = ref(20)
const listTotal = ref(0)
const listFilter = ref({ station_type: '', station_status: '', keyword: '' })

const dimension = ref('station_status')
const dimensionData = ref({ dimension: '', data: [] })
const timeRange = ref('3years')
const customDateRange = ref([])
const timeData = ref({ dimension: '', data: [] })

const colors = ['#409EFF', '#67C23A', '#E6A23C', '#F56C6C', '#909399', '#9B59B6', '#1ABC9C', '#34495E']

const pieOption = computed(() => ({
  tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
  legend: { bottom: 0, type: 'scroll' },
  series: [{
    type: 'pie', radius: ['35%', '65%'],
    data: (dimensionData.value.data || []).map((d, i) => ({ ...d, itemStyle: { color: colors[i % colors.length] } })),
    emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0,0,0,0.5)' } }
  }]
}))

const barOption = computed(() => ({
  tooltip: { trigger: 'axis' },
  grid: { left: '3%', right: '4%', bottom: '15%', containLabel: true },
  xAxis: { type: 'category', data: (dimensionData.value.data || []).map(d => d.name), axisLabel: { rotate: 30 } },
  yAxis: { type: 'value' },
  series: [{
    type: 'bar', data: (dimensionData.value.data || []).map((d, i) => ({ value: d.value, itemStyle: { color: colors[i % colors.length] } })),
    barWidth: '40%', label: { show: true, position: 'top' }
  }]
}))

const timePieOption = computed(() => ({
  tooltip: { trigger: 'item', formatter: '{b}: {c} ({d}%)' },
  legend: { bottom: 0 },
  series: [{
    type: 'pie', radius: ['35%', '65%'],
    data: (timeData.value.data || []).map((d, i) => ({ ...d, itemStyle: { color: colors[i % colors.length] } }))
  }]
}))

const timeBarOption = computed(() => ({
  tooltip: { trigger: 'axis' },
  grid: { left: '3%', right: '4%', bottom: '10%', containLabel: true },
  xAxis: { type: 'category', data: (timeData.value.data || []).map(d => d.name) },
  yAxis: { type: 'value' },
  series: [{
    type: 'bar', data: (timeData.value.data || []).map((d, i) => ({ value: d.value, itemStyle: { color: colors[i % colors.length] } })),
    barWidth: '40%', label: { show: true, position: 'top' }
  }]
}))

const loadList = async () => {
  try {
    const params = { page: listPage.value, page_size: listPageSize.value }
    if (listFilter.value.station_type) params.station_type = listFilter.value.station_type
    if (listFilter.value.station_status) params.station_status = listFilter.value.station_status
    if (listFilter.value.keyword) params.keyword = listFilter.value.keyword
    const res = await getPostdocList(params)
    postdocList.value = res.items || []
    listTotal.value = res.total || 0
  } catch {}
}

const loadDimensionData = async () => {
  try { dimensionData.value = await getDimensionAnalysis({ dimension: dimension.value }) } catch {}
}

const loadTimeData = async () => {
  try {
    const params = { time_range: timeRange.value }
    if (timeRange.value === 'custom' && customDateRange.value?.length === 2) {
      params.start_date = customDateRange.value[0]
      params.end_date = customDateRange.value[1]
    }
    timeData.value = await getTimeAnalysis(params)
  } catch {}
}

const handleExport = async () => {
  try {
    const params = {}
    if (listFilter.value.station_type) params.station_type = listFilter.value.station_type
    if (listFilter.value.station_status) params.station_status = listFilter.value.station_status
    const blob = await exportData(params)
    const url = window.URL.createObjectURL(new Blob([blob]))
    const a = document.createElement('a'); a.href = url; a.download = '博士后名单.xlsx'; a.click()
    window.URL.revokeObjectURL(url)
  } catch {}
}

const handleExportDimension = async () => {
  try {
    const blob = await exportData({ dimension: dimension.value })
    const url = window.URL.createObjectURL(new Blob([blob]))
    const a = document.createElement('a'); a.href = url; a.download = '统计分析数据.xlsx'; a.click()
    window.URL.revokeObjectURL(url)
  } catch {}
}

const handleExportTime = async () => {
  try {
    const blob = await exportData({})
    const url = window.URL.createObjectURL(new Blob([blob]))
    const a = document.createElement('a'); a.href = url; a.download = '博士后名单.xlsx'; a.click()
    window.URL.revokeObjectURL(url)
  } catch {}
}

onMounted(() => { loadList(); loadDimensionData(); loadTimeData() })
</script>

<style scoped>
.statistics-page { border-radius: 8px; }
</style>
