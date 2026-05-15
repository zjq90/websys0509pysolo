import { createSSRApp } from 'vue'
import App from './App.vue'
import store from './store'
import { request } from './utils/request'

export function createApp() {
  const app = createSSRApp(App)
  
  // 挂载store
  app.use(store)
  
  // 挂载全局方法
  app.config.globalProperties.$request = request
  
  return {
    app
  }
}
