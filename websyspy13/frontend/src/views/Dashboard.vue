<template>
  <div class="dashboard">
    <el-row :gutter="20" class="stat-row">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top: 3px solid #409EFF">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">博士后总数</div>
              <div class="stat-value">{{ overview.total || 0 }}</div>
            </div>
            <el-icon :size="48" color="#409EFF"><User /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top: 3px solid #67C23A">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">在站人数</div>
              <div class="stat-value">{{ overview.in_station || 0 }}</div>
            </div>
            <el-icon :size="48" color="#67C23A"><Check /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top: 3px solid #E6A23C">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">已出站</div>
              <div class="stat-value">{{ overview.out_station || 0 }}</div>
            </div>
            <el-icon :size="48" color="#E6A23C"><CircleCheck /></el-icon>
          </div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card" style="border-top: 3px solid #909399">
          <div class="stat-content">
            <div class="stat-info">
              <div class="stat-label">未进站</div>
              <div class="stat-value">{{ overview.not_entered || 0 }}</div>
            </div>
            <el-icon :size="48" color="#909399"><Clock /></el-icon>
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top:20px">
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span style="font-weight:600">站点类型分布</span></template>
          <div style="display:flex;justify-content:center">
            <v-chart :option="stationTypeOption" style="height:300px;width:100%" autoresize />
          </div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header><span style="font-weight:600">在站状态分布</span></template>
          <div style="display:flex;justify-content:center">
            <v-chart :option="statusOption" style="height:300px;width:100%" autoresize />
          </div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top:20px">
      <el-col :span="24">
        <el-card shadow="hover">
          <template #header><span style="font-weight:600">快捷操作</span></template>
          <el-row :gutter="16">
            <el-col :span="6" v-if="user.role === 'postdoc'">
              <router-link to="/profile">
                <div class="quick-action"><el-icon :size="32" color="#409EFF"><Edit /></el-icon><span>填写资料</span></div>
              </router-link>
            </el-col>
            <el-col :span="6" v-if="user.role === 'postdoc'">
              <router-link to="/application">
                <div class="quick-action"><el-icon :size="32" color="#67C23A"><Document /></el-icon><span>进出站申请</span></div>
              </router-link>
            </el-col>
            <el-col :span="6" v-if="user.role === 'admin'">
              <router-link to="/approval">
                <div class="quick-action"><el-icon :size="32" color="#E6A23C"><Checked /></el-icon><span>审批管理</span></div>
              </router-link>
            </el-col>
            <el-col :span="6">
              <router-link to="/statistics">
                <div class="quick-action"><el-icon :size="32" color="#F56C6C"><TrendCharts /></el-icon><span>统计分析</span></div>
              </router-link>
            </el-col>
            <el-col :span="6">
              <router-link to="/exit-check">
                <div class="quick-action"><el-icon :size="32" color="#9B59B6"><CircleCheck /></el-icon><span>出站条件</span></div>
              </router-link>
            </el-col>
          </el-row>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { PieChart } from 'echarts/charts'
import { TitleComponent, TooltipComponent, LegendComponent } from 'echarts/components'
import VChart from 'vue-echarts'
import { getOverview } from '../api/statistics'

use([CanvasRenderer, PieChart, TitleComponent, TooltipComponent, LegendComponent])

const overview = ref({})
const user = computed(() => {
  try { return JSON.parse(localStorage.getItem('user') || '{}') } catch { return {} }
})

const stationTypeOption = computed(() => ({
  tooltip: { trigger: 'item' },
  legend: { bottom: 0 },
  series: [{
    type: 'pie',
    radius: ['40%', '70%'],
    data: [
      { value: overview.value.workstation || 0, name: '工作站', itemStyle: { color: '#409EFF' } },
      { value: overview.value.mobile_station || 0, name: '流动站', itemStyle: { color: '#67C23A' } }
    ]
  }]
}))

const statusOption = computed(() => ({
  tooltip: { trigger: 'item' },
  legend: { bottom: 0 },
  series: [{
    type: 'pie',
    radius: ['40%', '70%'],
    data: [
      { value: overview.value.in_station || 0, name: '在站', itemStyle: { color: '#67C23A' } },
      { value: overview.value.out_station || 0, name: '已出站', itemStyle: { color: '#E6A23C' } },
      { value: overview.value.not_entered || 0, name: '未进站', itemStyle: { color: '#909399' } },
      { value: overview.value.withdrawn || 0, name: '已退站', itemStyle: { color: '#F56C6C' } }
    ]
  }]
}))

onMounted(async () => {
  try { overview.value = await getOverview() } catch {}
})
</script>

<style scoped>
.stat-card { border-radius: 8px; }
.stat-content { display: flex; align-items: center; justify-content: space-between; }
.stat-label { font-size: 14px; color: #909399; margin-bottom: 8px; }
.stat-value { font-size: 32px; font-weight: 700; color: #303133; }
.quick-action {
  display: flex; flex-direction: column; align-items: center; gap: 8px;
  padding: 24px 16px; border-radius: 8px; background: #f5f7fa; cursor: pointer;
  transition: all 0.3s;
}
.quick-action:hover { background: #ecf5ff; transform: translateY(-2px); }
.quick-action span { color: #606266; font-size: 14px; }
a { text-decoration: none; }
</style>
