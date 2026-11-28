const requestTimeout = 125_000
const timeoutMessage = 'AI 请求超时。若涉及数据变更，请先到对应管理页面确认结果。'
const responseMessage = 'AI 助手未返回可显示的回复。'

function statusMessage(status) {
  switch (status) {
    case 401: return '登录已失效，请重新登录后再使用 AI 助手。'
    case 403: return '当前账号没有权限执行此请求。'
    case 408:
    case 504: return timeoutMessage
    case 422: return 'AI 助手无法处理此请求，请检查输入。'
    case 429: return 'AI 助手当前请求较多，请稍后再试。'
    case 502:
    case 503: return '暂时无法连接 AI 服务，请确认服务已启动。'
    default: return 'AI 助手暂时无法完成请求。'
  }
}

export async function sendChatMessage(message, { token, signal } = {}) {
  if (!token) throw new Error('请登录后再使用 AI 助手。')
  signal?.throwIfAborted()

  const controller = new AbortController()
  const abort = () => controller.abort(signal.reason)
  signal?.addEventListener('abort', abort, { once: true })
  let timedOut = false
  const timer = setTimeout(() => {
    timedOut = true
    controller.abort()
  }, requestTimeout)

  try {
    const response = await fetch('/ai/chat', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', token },
      body: JSON.stringify({ message }),
      signal: controller.signal,
    })

    if (!response.ok) throw new Error(statusMessage(response.status))

    const data = await response.json()
    if (!Array.isArray(data?.replies) || !data.replies.every((reply) => typeof reply === 'string')) {
      throw new Error(responseMessage)
    }

    const replies = data.replies.filter((reply) => reply.trim())
    if (!replies.length) throw new Error(responseMessage)
    return replies
  } catch (error) {
    if (signal?.aborted) throw signal.reason
    if (timedOut) throw new Error(timeoutMessage)
    if (error instanceof SyntaxError) throw new Error(responseMessage)
    if (error instanceof TypeError) throw new Error('无法连接 AI 助手，请检查网络连接。')
    throw error
  } finally {
    clearTimeout(timer)
    signal?.removeEventListener('abort', abort)
  }
}
