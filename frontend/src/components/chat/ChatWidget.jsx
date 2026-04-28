import { useChatStore } from '../../store/chatStore'
import { useChat } from '../../hooks/useChat'
import { useSession } from '../../hooks/useSession'
import { MessageList } from './MessageList'
import { InputBar } from './InputBar'
import { QuickReplies } from './QuickReplies'
import { EscalationBanner } from './EscalationBanner'

export function ChatWidget() {
  const { messages, isLoading, escalated, error } = useChatStore()
  const { sendMessage } = useChat()
  const { sessionId } = useSession()

  const showQuickReplies = messages.length === 0

  return (
    <div className="relative flex h-full flex-col overflow-hidden bg-transparent">
      <div className="pointer-events-none absolute inset-x-0 top-0 h-20 bg-gradient-to-b from-white/55 to-transparent" />

      {error && (
        <div className="mx-4 mt-3 rounded-xl border border-red-300/60 bg-red-50/80 px-4 py-2.5 text-sm text-red-700 animate-slide-up md:mx-6">
          {error}
        </div>
      )}

      {!messages.length && sessionId && (
        <p className="mx-4 mt-3 text-xs font-medium tracking-wide text-slate-500 md:mx-6">Resume your current conversation or start with a quick prompt.</p>
      )}

      <MessageList messages={messages} isLoading={isLoading} />

      {escalated && <EscalationBanner />}

      {showQuickReplies && !isLoading && (
        <QuickReplies onSelect={sendMessage} />
      )}

      <InputBar onSend={sendMessage} disabled={isLoading} />
    </div>
  )
}
