<template>
  <div class="science">
    <el-card class="story-card">
      <template #header>
        <div class="card-header">
          <span>📖 曼德尔的故事</span>
        </div>
      </template>
      
      <div class="story-content">
        <div class="story-section">
          <h3>🎯 曼德尔是谁？</h3>
          <p>
            斯蒂芬·曼德尔（Stefan Mandel）是一位罗马尼亚数学家，他在20世纪60年代开发了一种彩票算法。
            当时，罗马尼亚的彩票头奖金额足以改变一个人的命运，但中奖概率却非常低。
          </p>
        </div>
        
        <div class="story-section">
          <h3>💡 他的发明</h3>
          <p>
            曼德尔的核心思想是：通过数学方法，将彩票的所有可能组合进行"冷凝"压缩，
            只保留那些概率较高的组合，从而大幅降低购买成本。
            他设计了一个复杂的算法，可以在数千种组合中筛选出最有可能中奖的号码。
          </p>
        </div>
        
        <div class="story-section">
          <h3>🏆 传奇战绩</h3>
          <p>
            他最著名的成就是在1992年，通过组织一个2000人的投资团队，
            购买了弗吉尼亚州彩票700万种组合中的550万种，成功中得头奖2700万美元！
            这是历史上最著名的一次彩票套利事件。
          </p>
        </div>

        <div class="story-section">
          <h3>⚙️ 组合冷凝算法原理</h3>
          <ul class="principle-list">
            <li>从历史数据中提取高频号码，生成候选池</li>
            <li>基于奇偶比、区间分布、和值等条件过滤组合</li>
            <li>锁定高频号码作为"固定号"，仅保留少量变量</li>
            <li>将原1772万种组合压缩至数千种</li>
          </ul>
        </div>
      </div>
    </el-card>

    <el-card class="probability-card">
      <template #header>
        <div class="card-header">
          <span>📊 概率知识科普</span>
        </div>
      </template>

      <el-alert
        title="⚠️ 重要提醒"
        type="warning"
        :closable="false"
        show-icon
        style="margin-bottom: 20px"
      >
        <template #default>
          <p>彩票本质是随机概率事件，没有任何算法可以保证中奖！</p>
          <p>本应用仅为娱乐和算法演示用途，请理性购彩，量力而行！</p>
        </template>
      </el-alert>

      <h3>🎲 双色球中奖概率</h3>
      <el-table :data="probabilityData" stripe style="width: 100%; margin-top: 15px">
        <el-table-column prop="level" label="奖项" width="120" />
        <el-table-column prop="condition" label="中奖条件" />
        <el-table-column prop="probability" label="中奖概率" width="200" />
      </el-table>

      <div class="probability-tip">
        <el-icon color="#e6a23c"><Warning /></el-icon>
        <span>双色球一等奖的中奖概率约为1/1772万，相当于连续抛硬币24次都是正面的概率！</span>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Warning } from '@element-plus/icons-vue'

const probabilityData = ref([
  { level: '一等奖', condition: '6个红球 + 1个蓝球', probability: '1/17,721,088' },
  { level: '二等奖', condition: '6个红球', probability: '1/1,181,406' },
  { level: '三等奖', condition: '5个红球 + 1个蓝球', probability: '1/109,389' },
  { level: '四等奖', condition: '5个红球 或 4个红球+1个蓝球', probability: '1/2,302' },
  { level: '五等奖', condition: '4个红球 或 3个红球+1个蓝球', probability: '1/129' },
  { level: '六等奖', condition: '2个红球+1个蓝球 或 1个红球+1个蓝球 或 蓝球', probability: '1/17' }
])
</script>

<style scoped>
.science {
  max-width: 800px;
  margin: 0 auto;
}

.story-card {
  margin-bottom: 20px;
}

.card-header {
  font-weight: bold;
}

.story-content {
  line-height: 1.8;
}

.story-section {
  margin-bottom: 25px;
}

.story-section h3 {
  margin-bottom: 10px;
  color: #303133;
  border-left: 4px solid #667eea;
  padding-left: 12px;
}

.story-section p {
  color: #606266;
  text-indent: 2em;
}

.principle-list {
  list-style: none;
  padding: 0;
}

.principle-list li {
  padding: 8px 0;
  padding-left: 24px;
  position: relative;
  color: #606266;
}

.principle-list li::before {
  content: '✓';
  position: absolute;
  left: 0;
  color: #67c23a;
  font-weight: bold;
}

.probability-card {
  margin-bottom: 20px;
}

.probability-tip {
  margin-top: 20px;
  padding: 15px;
  background: #fdf6ec;
  border-radius: 8px;
  display: flex;
  align-items: flex-start;
  gap: 10px;
  color: #e6a23c;
}
</style>
