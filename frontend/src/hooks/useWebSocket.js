import { useEffect, useRef, useCallback } from 'react'
import { WS_BASE_URL } from '../config/constants'
import { useChatStore } from '../store/chatStore'

export function useWebSocket(sessionId) {
  const ws = useRef(null)
  const { addBotMessage, setLoading } = useChatStore()
  const reconnectTimer = useRef(null)

  const connect = useCallback(() => {
    if (!sessionId) return
    const url = `${WS_BASE_URL}/chat/${sessionId}/`
    ws.current = new WebSocket(url)

    ws.current.onmessage = (event) => {
      const data = JSON.parse(event.data)
      addBotMessage(data.reply, { intent: data.intent })
      setLoading(false)
    }

    ws.current.onclose = () => {
      reconnectTimer.current = setTimeout(connect, 3000)
    }

    ws.current.onerror = () => {
      ws.current?.close()
    }
  }, [sessionId])

  const sendWS = useCallback((message) => {
    if (ws.current?.readyState === WebSocket.OPEN) {
      ws.current.send(JSON.stringify({ message }))
      return true
    }
    return false
  }, [])

  useEffect(() => {
    connect()
    return () => {
      clearTimeout(reconnectTimer.current)
      ws.current?.close()
    }
  }, [connect])

  return { sendWS }
}
