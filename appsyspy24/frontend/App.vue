<template>
  <div class="app-container">
    <div class="app-content">
      <router-view />
    </div>
    <div class="tab-bar">
      <div 
        v-for="item in tabs" 
        :key="item.path" 
        class="tab-item"
        :class="{ active: $route.path === item.path }"
        @click="$router.push(item.path)"
      >
        <div class="tab-icon">{{ item.icon }}</div>
        <div class="tab-text">{{ item.text }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const tabs = ref([
  { path: '/calculator', text: '计算器', icon: '🧮' },
  { path: '/compare', text: '方案对比', icon: '📊' },
  { path: '/repayment', text: '还款管理', icon: '📅' },
  { path: '/tax', text: '税费估算', icon: '💰' },
  { path: '/lpr', text: 'LPR利率', icon: '📈' }
])
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html, body, #app {
  width: 100%;
  height: 100%;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  font-size: 14px;
  color: #2D3748;
  background-color: #F7FAFC;
}

.app-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
  width: 100%;
  max-width: 750px;
  margin: 0 auto;
  background: #F7FAFC;
}

.app-content {
  flex: 1;
  overflow-y: auto;
  padding-bottom: 80px;
}

.tab-bar {
  display: flex;
  height: 70px;
  background: #FFFFFF;
  border-top: 1px solid #E2E8F0;
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 750px;
  z-index: 100;
}

.tab-item {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: #718096;
  transition: all 0.3s;
}

.tab-item.active {
  color: #2B6CB0;
}

.tab-icon {
  font-size: 22px;
  margin-bottom: 2px;
}

.tab-text {
  font-size: 11px;
  font-weight: 500;
}

@media (max-width: 750px) {
  .app-container {
    max-width: 100%;
  }
  .tab-bar {
    max-width: 100%;
  }
}
</style>
