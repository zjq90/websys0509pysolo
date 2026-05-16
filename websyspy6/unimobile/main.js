import { createSSRApp } from 'vue'
import App from './App.vue'

export function createApp() {
    const app = createSSRApp(App)
    
    app.config.globalProperties.$BASE_URL = 'http://localhost:8000'
    
    return {
        app
    }
}
