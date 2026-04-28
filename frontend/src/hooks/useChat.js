import { useCallback } from 'react'
import { useChatStore } from '../store/chatStore'
import { useSession } from './useSession'
import { postMessage } from '../api/chat'
import { isValidMessage } from '../utils/validators'

export function useChat() {
  const { addUserMessage, addBotMessage, setLoading, setError, clearError, isLoading } = useChatStore()
  const { sessionId, initSession } = useSession()

  const sendMessage = useCallback(async (text) => {
    if (!isValidMessage(text) || isLoading) return

    clearError()
    addUserMessage(text)
    setLoading(true)

    try {
      const response = await postMessage({
        sessionId,
        message: text,
        platform: 'web',
      })

      if (!sessionId) {
        initSession(response.session_id)
      }

      addBotMessage(response.reply, {
        intent: response.intent,
        toolCalls: response.tool_calls,
        latencyMs: response.latency_ms,
        escalated: response.escalated,
      })
    } catch (err) {
      setError(err.message)
      addBotMessage("Sorry, I'm having trouble right now. Please try again.", {})
    } finally {
      setLoading(false)
    }
  }, [sessionId, isLoading])

  return { sendMessage, isLoading }
}
