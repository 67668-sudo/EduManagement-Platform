const loginStorageKey = 'loginUser'

export function readLoginSession() {
  const path = window.location.pathname.replace(/\/+$/, '').toLowerCase()
  if (path === '/login' || path === '/login-phone.html') return null

  try {
    const user = JSON.parse(window.localStorage.getItem(loginStorageKey))
    if (typeof user?.token !== 'string' || !user.token.trim()) return null

    if (Number.isInteger(user.id) || (typeof user.id === 'string' && user.id.trim())) {
      return { accountId: `id:${user.id}`, token: user.token }
    }
    if (typeof user.username === 'string' && user.username.trim()) {
      return { accountId: `username:${user.username}`, token: user.token }
    }
  } catch {
    return null
  }

  return null
}

export function watchLoginSession(onChange) {
  let session = readLoginSession()
  let pathname = window.location.pathname
  onChange(session)

  const sync = () => {
    pathname = window.location.pathname
    const next = readLoginSession()
    if (next?.accountId === session?.accountId && next?.token === session?.token) return

    session = next
    onChange(session)
  }

  const handleStorage = (event) => {
    if (event.key === loginStorageKey || event.key === null) sync()
  }

  // Vue Router writes same-tab history without firing a popstate event.
  const app = document.getElementById('app')
  const observer = new MutationObserver(() => {
    if (window.location.pathname !== pathname) sync()
  })
  if (app) observer.observe(app, { childList: true, subtree: true })

  // The existing token renewal also writes localStorage in the current tab.
  const poll = window.setInterval(sync, 500)
  window.addEventListener('storage', handleStorage)
  window.addEventListener('popstate', sync)

  return () => {
    observer.disconnect()
    window.clearInterval(poll)
    window.removeEventListener('storage', handleStorage)
    window.removeEventListener('popstate', sync)
  }
}
