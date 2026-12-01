const requestTimeout = 125_000
const timeoutMessage = 'AI 请求超时。若涉及数据变更，请先到对应管理页面确认结果。'
const responseMessage = 'AI 助手未返回可显示的回复。'
const missingThreadMessage = 'AI 服务未返回会话标识，请确认后端支持多会话。'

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

export async function sendChatMessage(message, { token, threadId = null, signal } = {}) {
  if (!token) throw new Error('请登录后再使用 AI 助手。')
  signal?.throwIfAborted()

  const body = { message }
  if (threadId !== null) body.thread_id = threadId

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
      body: JSON.stringify(body),
      signal: controller.signal,
    })

    if (response.status === 422 && threadId === null) {
      const validation = await response.json().catch(() => null)
      if (Array.isArray(validation?.detail) && validation.detail.some((issue) =>
        issue?.loc?.[0] === 'body' && issue.loc[1] === 'thread_id'
      )) {
        throw new Error('AI 服务暂不接受新会话请求，请确认多会话接口已更新。')
      }
    }
    if (!response.ok) throw new Error(statusMessage(response.status))

    const data = await response.json()
    if (!Array.isArray(data?.replies) || !data.replies.every((reply) => typeof reply === 'string')) {
      throw new Error(responseMessage)
    }

    const responseThreadId = data.thread_id
    if (typeof responseThreadId !== 'string' || !responseThreadId.trim()) {
      throw new Error(missingThreadMessage)
    }
    if (threadId !== null && responseThreadId !== threadId) {
      throw new Error('AI 服务返回的会话标识与当前请求不一致。')
    }

    return {
      replies: data.replies.filter((reply) => reply.trim()),
      threadId: responseThreadId,
    }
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
