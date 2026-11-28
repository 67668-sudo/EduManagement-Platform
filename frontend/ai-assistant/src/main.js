import { createApp, h, onUnmounted, shallowRef } from 'vue'
import AiAssistant from './AiAssistant.vue'
import { watchLoginSession } from './auth.js'

const mountPoint = document.createElement('div')
mountPoint.id = 'tlias-ai-root'
document.body.append(mountPoint)

createApp({
  setup() {
    const session = shallowRef(null)
    const stopWatching = watchLoginSession((currentSession) => {
      session.value = currentSession
    })
    onUnmounted(stopWatching)

    return () => {
      const accountId = session.value?.accountId
      return accountId ? h(AiAssistant, { key: accountId, accountId }) : null
    }
  },
}).mount(mountPoint)
