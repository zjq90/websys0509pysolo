(function() {
  const originalAssign = Object.assign
  Object.assign = function(target, ...sources) {
    if (target !== null && target !== undefined && typeof target === 'object') {
      if (Object.isFrozen(target) || !Object.isExtensible(target)) {
        target = { ...target }
      }
    }
    return originalAssign.apply(Object, [target, ...sources])
  }
})()

import { createSSRApp } from 'vue'
import App from './App.vue'

export function createApp() {
  const app = createSSRApp(App)
  return {
    app
  }
}
