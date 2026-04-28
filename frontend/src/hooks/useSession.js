import { useSessionStore } from '../store/sessionStore'
import { useChatStore } from '../store/chatStore'
import { closeSession } from '../api/chat'

export function useSession() {
  const { sessionId, setSessionId, clearSession } = useSessionStore()
  const { clearMessages } = useChatStore()

  const initSession = (id) => {
    setSessionId(id)
  }

  const endSession = async () => {
    if (sessionId) {
      try { await closeSession(sessionId) } catch (_) {}
    }
    clearSession()
    clearMessages()
  }

  return { sessionId, initSession, endSession }
}
