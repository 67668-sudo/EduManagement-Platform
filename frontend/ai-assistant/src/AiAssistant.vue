<script setup>
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { sendChatMessage } from './api.js'
import { readLoginSession } from './auth.js'

const props = defineProps({
  accountId: { type: String, required: true },
})

const suggestions = [
  '查询员工【姓名】的信息',
  '新增一个班级【班级名称】',
  '查询班主任【姓名】负责的班级',
  '查询学生【姓名】的违纪情况',
  '为学生【姓名】添加一条违纪记录',
]

const isOpen = ref(false)
const isSending = ref(false)
const connection = ref('waiting')
const draft = ref('')
const messages = ref([])
const errorMessage = ref('')
const launcher = ref(null)
const panel = ref(null)
const transcript = ref(null)
const composer = ref(null)
let messageId = 0
let request = null

const statusLabel = computed(() => {
  if (isSending.value) return '正在处理'
  if (connection.value === 'online') return '在线'
  if (connection.value === 'error') return '发送失败'
  return '待连接'
})

watch([isOpen, () => messages.value.length, isSending, errorMessage], () => {
  if (!transcript.value) return
  const hasContent = messages.value.length > 0 || errorMessage.value
  transcript.value.scrollTop = hasContent ? transcript.value.scrollHeight : 0
}, { flush: 'post' })

onBeforeUnmount(() => {
  request?.abort()
})

async function togglePanel() {
  if (isOpen.value) {
    closePanel()
    return
  }
  isOpen.value = true
  await nextTick()
  panel.value?.focus({ preventScroll: true })
}

function closePanel() {
  isOpen.value = false
  launcher.value?.focus({ preventScroll: true })
}

function handleEscape(event) {
  if (!isOpen.value || event.isComposing) return
  event.stopPropagation()
  closePanel()
}

function chooseSuggestion(suggestion) {
  draft.value = suggestion
  const start = suggestion.indexOf('【')
  const end = suggestion.indexOf('】', start)
  composer.value?.focus({ preventScroll: true })
  // The input value is updated by Vue on the next render.
  nextTick(() => composer.value?.setSelectionRange(start, end + 1))
}

function clearChat() {
  if (isSending.value) return
  messages.value = []
  draft.value = ''
  errorMessage.value = ''
  panel.value?.focus({ preventScroll: true })
}

function onComposerKeydown(event) {
  if (event.key !== 'Enter' || event.shiftKey || event.isComposing || event.keyCode === 229) return
  event.preventDefault()
  if (!event.repeat) void submitMessage()
}

function appendMessage(role, text) {
  messages.value.push({ id: ++messageId, role, text })
}

async function submitMessage() {
  const message = draft.value.trim()
  if (!message || isSending.value) return

  const session = readLoginSession()
  if (!session || session.accountId !== props.accountId) {
    errorMessage.value = '登录状态已失效，请重新登录后发送。'
    return
  }

  const controller = new AbortController()
  request = controller
  isSending.value = true
  errorMessage.value = ''
  draft.value = ''
  appendMessage('user', message)

  try {
    const replies = await sendChatMessage(message, {
      token: session.token,
      signal: controller.signal,
    })
    if (controller.signal.aborted || readLoginSession()?.accountId !== props.accountId) return

    connection.value = 'online'
    for (const reply of replies) appendMessage('assistant', reply)
  } catch (error) {
    if (controller.signal.aborted || readLoginSession()?.accountId !== props.accountId) return

    connection.value = 'error'
    errorMessage.value = error?.message || '暂时无法获取助手回复，请稍后再试。'
  } finally {
    if (request === controller) {
      request = null
      isSending.value = false
    }
  }
}
</script>

<template>
  <div class="assistant" lang="zh-CN" @keydown.esc="handleEscape">
    <section
      v-if="isOpen"
      id="tlias-ai-panel"
      ref="panel"
      class="assistant-panel"
      role="dialog"
      aria-labelledby="tlias-ai-heading"
      tabindex="-1"
    >
      <header class="assistant-header">
        <span class="assistant-mark" aria-hidden="true">✦</span>
        <div class="assistant-heading">
          <h2 id="tlias-ai-heading">TLias AI 智能助手</h2>
          <span class="assistant-status" :class="`status-${isSending ? 'working' : connection}`">
            {{ statusLabel }}
          </span>
        </div>
        <button
          type="button"
          class="assistant-action"
          :disabled="isSending || (!messages.length && !draft && !errorMessage)"
          aria-label="清空聊天"
          @click="clearChat"
        >
          清空
        </button>
        <button type="button" class="assistant-close" aria-label="关闭 AI 助手" @click="closePanel">
          <span aria-hidden="true">×</span>
        </button>
      </header>

      <div ref="transcript" class="assistant-transcript">
        <div v-if="!messages.length" class="assistant-welcome">
          <h3>你好，我是 TLias AI 智能管理助手</h3>
          <p>你可以用自然语言查询或管理员工、部门、班级和学生，也可以处理学生违纪记录。</p>
          <p>每条请求独立处理，请在消息里写明对象和操作。</p>
          <ul class="assistant-suggestions" aria-label="快捷示例">
            <li v-for="suggestion in suggestions" :key="suggestion">
              <button type="button" @click="chooseSuggestion(suggestion)">
                {{ suggestion }}<span aria-hidden="true">→</span>
              </button>
            </li>
          </ul>
        </div>

        <div v-else role="log" aria-label="聊天记录" class="assistant-log">
          <article
            v-for="message in messages"
            :key="message.id"
            class="assistant-message"
            :class="`message-${message.role}`"
          >
            <span class="assistant-sr-only">{{ message.role === 'user' ? '你' : 'AI 助手' }}</span>
            <p>{{ message.text }}</p>
          </article>
        </div>

        <div v-if="isSending" class="assistant-loading" role="status">
          <span class="assistant-spinner" aria-hidden="true"></span>
          AI 正在处理请求
        </div>
        <div v-if="errorMessage" class="assistant-error" role="alert">{{ errorMessage }}</div>
      </div>

      <form class="assistant-composer" @submit.prevent="submitMessage">
        <div class="assistant-input-row">
          <textarea
            ref="composer"
            v-model="draft"
            rows="2"
            aria-label="输入消息"
            aria-describedby="tlias-ai-keyboard"
            placeholder="输入你想查询或办理的事项"
            @keydown="onComposerKeydown"
          ></textarea>
          <button type="submit" class="assistant-send" :disabled="isSending || !draft.trim()">
            发送
          </button>
        </div>
        <p id="tlias-ai-keyboard">Enter 发送 · Shift + Enter 换行</p>
      </form>
    </section>

    <button
      ref="launcher"
      type="button"
      class="assistant-launcher"
      :aria-label="isOpen ? '收起 TLias AI 助手' : '打开 TLias AI 助手'"
      :aria-expanded="isOpen"
      :aria-controls="isOpen ? 'tlias-ai-panel' : undefined"
      title="TLias AI 助手"
      @click="togglePanel"
    >
      <span v-if="isOpen" aria-hidden="true">×</span>
      <span v-else class="assistant-launcher-mark" aria-hidden="true">✦</span>
    </button>
  </div>
</template>

<style scoped>
.assistant {
  --assistant-edge: 24px;
  --assistant-bottom: max(var(--assistant-edge), env(safe-area-inset-bottom));
  --assistant-right: max(var(--assistant-edge), env(safe-area-inset-right));
  --assistant-text: var(--el-text-color-primary, #233344);
  --assistant-muted: var(--el-text-color-regular, #536476);
  --assistant-line: var(--el-border-color-light, #e3eaf2);
  --assistant-surface: var(--el-bg-color, #fff);
  --assistant-tint: var(--el-color-primary-light-9, #ecf5ff);
  --assistant-blue: #2069ae;
  position: fixed;
  z-index: 1900;
  right: var(--assistant-right);
  bottom: var(--assistant-bottom);
  color: var(--assistant-text);
  font-family: inherit;
  line-height: 1.5;
}

.assistant *,
.assistant *::before,
.assistant *::after {
  box-sizing: border-box;
}

.assistant button,
.assistant textarea {
  font-family: inherit;
}

.assistant button {
  cursor: pointer;
}

.assistant button:focus-visible,
.assistant textarea:focus-visible {
  outline: 2px solid var(--assistant-blue);
  outline-offset: 2px;
}

.assistant button:disabled {
  cursor: default;
}

.assistant-launcher {
  display: grid;
  width: 54px;
  height: 54px;
  place-items: center;
  border: 0;
  border-radius: 50%;
  background: var(--assistant-blue);
  color: #fff;
  box-shadow: 0 5px 14px #163c7260;
}

.assistant-launcher:hover,
.assistant-send:not(:disabled):hover {
  background: #175893;
}

.assistant-launcher > span {
  font-size: 29px;
  line-height: 1;
}

.assistant-mark,
.assistant-launcher-mark {
  position: relative;
}

.assistant-mark::after,
.assistant-launcher-mark::after {
  position: absolute;
  top: -0.17em;
  right: -0.27em;
  content: '✦';
  font-size: 0.48em;
}

.assistant-mark::after {
  top: 8px;
  right: 6px;
}

.assistant-panel {
  position: absolute;
  right: 0;
  bottom: 68px;
  display: flex;
  width: min(424px, calc(100vw - var(--assistant-right) - max(var(--assistant-edge), env(safe-area-inset-left))));
  height: min(612px, calc(100vh - var(--assistant-bottom) - 84px));
  height: min(612px, calc(100dvh - var(--assistant-bottom) - 84px));
  flex-direction: column;
  overflow: hidden;
  border: 1px solid var(--assistant-line);
  border-radius: 18px;
  background: var(--assistant-surface);
  box-shadow: 0 14px 42px #284b7330, 0 3px 12px #284b7310;
}

.assistant-panel:focus {
  outline: none;
}

.assistant-header {
  display: flex;
  flex: none;
  align-items: center;
  gap: 10px;
  padding: 13px 14px 13px 16px;
  border-bottom: 1px solid var(--assistant-line);
}

.assistant-mark {
  display: grid;
  width: 39px;
  height: 39px;
  flex: none;
  place-items: center;
  border-radius: 12px;
  background: var(--assistant-tint);
  color: var(--assistant-blue);
  font-size: 21px;
  line-height: 1;
}

.assistant-heading {
  min-width: 0;
  flex: 1;
}

.assistant-heading h2,
.assistant-welcome h3 {
  margin: 0;
  font-size: 16px;
  font-weight: 650;
  line-height: 1.35;
}

.assistant-status {
  display: flex;
  align-items: center;
  gap: 5px;
  margin-top: 3px;
  color: var(--assistant-muted);
  font-size: 12px;
}

.assistant-status::before {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #93a3b4;
  content: '';
}

.status-online::before { background: #28875d; }
.status-working::before { background: var(--assistant-blue); }
.status-error::before { background: #b34d43; }

.assistant-action,
.assistant-close {
  display: grid;
  min-width: 36px;
  height: 36px;
  flex: none;
  place-items: center;
  padding: 0 5px;
  border: 0;
  border-radius: 8px;
  background: transparent;
  color: var(--assistant-muted);
}

.assistant-action {
  font-size: 13px;
}

.assistant-action:disabled {
  opacity: 0.5;
}

.assistant-close span {
  font-size: 24px;
  line-height: 1;
}

.assistant-action:not(:disabled):hover,
.assistant-close:hover {
  background: var(--assistant-tint);
  color: var(--assistant-blue);
}

.assistant-transcript {
  min-height: 0;
  flex: 1;
  overflow-y: auto;
  overscroll-behavior-y: contain;
  padding: 16px;
  background: var(--el-fill-color-extra-light, #f7f9fc);
}

.assistant-welcome {
  padding: 14px;
  border: 1px solid var(--assistant-line);
  border-radius: 13px;
  background: var(--assistant-surface);
}

.assistant-welcome p {
  margin: 9px 0 0;
  color: var(--assistant-muted);
  font-size: 13px;
}

.assistant-suggestions {
  display: grid;
  gap: 6px;
  margin: 13px 0 0;
  padding: 0;
  list-style: none;
}

.assistant-suggestions button {
  display: flex;
  width: 100%;
  min-height: 34px;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  padding: 6px 9px;
  border: 1px solid var(--assistant-line);
  border-radius: 8px;
  background: var(--assistant-surface);
  color: var(--assistant-blue);
  font-size: 13px;
  text-align: left;
}

.assistant-suggestions button:hover {
  background: var(--assistant-tint);
}

.assistant-log {
  display: grid;
  gap: 10px;
}

.assistant-message {
  justify-self: start;
  max-width: 90%;
  min-width: 0;
  padding: 8px 11px;
  border: 1px solid var(--assistant-line);
  border-radius: 4px 12px 12px;
  background: var(--assistant-surface);
}

.assistant-message p {
  margin: 0;
  font-size: 14px;
  overflow-wrap: anywhere;
  white-space: pre-wrap;
}

.message-user {
  justify-self: end;
  border-color: transparent;
  border-radius: 12px 4px 12px 12px;
  background: var(--assistant-tint);
  color: #194b78;
}

.assistant-loading,
.assistant-error {
  width: fit-content;
  max-width: 100%;
  margin-top: 10px;
  padding: 8px 10px;
  border-radius: 8px;
  font-size: 13px;
  overflow-wrap: anywhere;
}

.assistant-loading {
  display: flex;
  align-items: center;
  gap: 7px;
  background: var(--assistant-surface);
  color: var(--assistant-muted);
}

.assistant-spinner {
  width: 13px;
  height: 13px;
  flex: none;
  border: 2px solid var(--assistant-line);
  border-top-color: var(--assistant-blue);
  border-radius: 50%;
  animation: assistant-spin 0.85s linear infinite;
}

@keyframes assistant-spin {
  to { transform: rotate(360deg); }
}

.assistant-error {
  background: #fff1ec;
  color: #8a372a;
}

.assistant-composer {
  flex: none;
  padding: 12px 14px 10px;
  border-top: 1px solid var(--assistant-line);
}

.assistant-input-row {
  display: flex;
  align-items: flex-end;
  gap: 8px;
}

.assistant-input-row textarea {
  min-width: 0;
  flex: 1;
  resize: none;
  padding: 8px 10px;
  border: 1px solid var(--assistant-line);
  border-radius: 9px;
  background: var(--assistant-surface);
  color: var(--assistant-text);
  font-size: 14px;
}

.assistant-send {
  min-height: 38px;
  padding: 0 13px;
  border: 0;
  border-radius: 8px;
  background: var(--assistant-blue);
  color: #fff;
  font-size: 14px;
}

.assistant-send:disabled {
  background: #e9eef4;
  color: #607386;
}

.assistant-composer > p {
  margin: 7px 0 0;
  color: var(--assistant-muted);
  font-size: 11px;
}

.assistant-sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip-path: inset(50%);
  white-space: nowrap;
}

@media (max-width: 480px) {
  .assistant { --assistant-edge: 12px; }
  .assistant-transcript { padding: 12px; }
  .assistant-input-row textarea { font-size: 16px; }
}

@media (prefers-reduced-motion: reduce) {
  .assistant-spinner { animation: none; }
}
</style>
