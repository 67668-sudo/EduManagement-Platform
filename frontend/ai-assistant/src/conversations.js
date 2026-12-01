const storagePrefix = 'tlias-ai:conversations:v1:'

export function createConversation() {
  const parts = crypto.getRandomValues(new Uint32Array(4))
  const id = Array.from(parts, (part) => part.toString(16).padStart(8, '0')).join('')
  const now = new Date().toISOString()

  return { id, threadId: null, title: '新对话', messages: [], createdAt: now, updatedAt: now }
}

function restoreConversation(value) {
  if (typeof value?.id !== 'string' || !value.id || !Array.isArray(value.messages)) return null

  const now = new Date().toISOString()
  return {
    id: value.id,
    threadId: typeof value.threadId === 'string' && value.threadId.trim() ? value.threadId : null,
    title: typeof value.title === 'string' && value.title.trim() ? value.title : '新对话',
    messages: value.messages
      .filter((message) => ['user', 'assistant'].includes(message?.role) && typeof message.text === 'string')
      .map(({ role, text }) => ({ role, text })),
    createdAt: typeof value.createdAt === 'string' ? value.createdAt : now,
    updatedAt: typeof value.updatedAt === 'string' ? value.updatedAt : now,
  }
}

export function loadConversationState(accountId) {
  try {
    const stored = JSON.parse(localStorage.getItem(storagePrefix + accountId))
    if (Array.isArray(stored?.conversations)) {
      const conversations = stored.conversations.map(restoreConversation).filter(Boolean)
      if (conversations.length) {
        const selected = conversations.find(({ id }) => id === stored.activeId)
        return { conversations, activeId: (selected ?? conversations[0]).id }
      }
    }
  } catch {
    // Unavailable or unreadable storage falls back to a new local conversation.
  }

  const conversation = createConversation()
  return { conversations: [conversation], activeId: conversation.id }
}

export function saveConversationState(accountId, { activeId, conversations }) {
  try {
    localStorage.setItem(storagePrefix + accountId, JSON.stringify({ activeId, conversations }))
    return true
  } catch {
    return false
  }
}

export function clearConversationState(accountId) {
  try {
    localStorage.removeItem(storagePrefix + accountId)
  } catch {
    // The current in-memory conversations are discarded with the account's component.
  }
}
