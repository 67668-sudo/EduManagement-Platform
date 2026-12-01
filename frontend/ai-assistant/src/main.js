import { createApp, h, onUnmounted, shallowRef } from 'vue'
import AiAssistant from './AiAssistant.vue'
import { watchLoginSession } from './auth.js'
import { clearConversationState } from './conversations.js'

const managementApp = document.getElementById('app')
if (managementApp) {
  // The bundled management layout can mount again after signing in.
  const updateHeaderTitle = () => {
    const title = managementApp.querySelector('.common-layout .el-header.header > span.title')
    if (title?.textContent.trim() === 'Tlias智能学习辅助系统') {
      title.textContent = 'EduManagement'
    }
  }
  updateHeaderTitle()
  new MutationObserver(updateHeaderTitle).observe(managementApp, { childList: true, subtree: true })
}

const mountPoint = document.createElement('div')
mountPoint.id = 'tlias-ai-root'
document.body.append(mountPoint)

createApp({
  setup() {
    const session = shallowRef(null)
    const stopWatching = watchLoginSession((currentSession) => {
      const previousAccount = session.value?.accountId
      if (previousAccount && previousAccount !== currentSession?.accountId) {
        clearConversationState(previousAccount)
      }
      session.value = currentSession
    })
    onUnmounted(stopWatching)

    return () => {
      const accountId = session.value?.accountId
      return accountId ? h(AiAssistant, { key: accountId, accountId }) : null
    }
  },
}).mount(mountPoint)
