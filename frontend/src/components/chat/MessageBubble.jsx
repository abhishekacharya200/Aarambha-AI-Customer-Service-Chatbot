import ReactMarkdown from 'react-markdown'
import { Avatar } from '../ui/Avatar'
import { IntentBadge } from './IntentBadge'
import { formatTime, formatLatency } from '../../utils/formatters'

export function MessageBubble({ message }) {
  const isUser = message.role === 'user'

  if (isUser) {
    return (
      <div className="flex justify-end animate-fade-in">
        <div className="flex flex-col items-end gap-1">
          <div className="chat-bubble-user">{message.content}</div>
          <span className="pr-1 text-xs text-slate-500">{formatTime(message.timestamp)}</span>
        </div>
      </div>
    )
  }

  return (
    <div className="flex items-end gap-2 animate-fade-in">
      <Avatar name="Bot" size="sm" />
      <div className="flex max-w-xs flex-col gap-1.5 lg:max-w-lg">
        <div className="chat-bubble-bot">
          <ReactMarkdown
            components={{
              p: ({ children }) => <p className="mb-1 last:mb-0">{children}</p>,
              a: ({ href, children }) => <a href={href} className="font-medium text-brand-700 underline" target="_blank" rel="noreferrer">{children}</a>,
              code: ({ children }) => <code className="rounded bg-emerald-50 px-1 py-0.5 font-mono text-xs text-emerald-900">{children}</code>,
            }}
          >
            {message.content}
          </ReactMarkdown>
        </div>
        <div className="flex items-center gap-2 pl-1">
          <span className="text-xs text-slate-500">{formatTime(message.timestamp)}</span>
          {message.intent && <IntentBadge intent={message.intent} />}
          {message.latencyMs && (
            <span className="rounded-full bg-slate-100 px-2 py-0.5 text-[11px] text-slate-500">{formatLatency(message.latencyMs)}</span>
          )}
        </div>
      </div>
    </div>
  )
}
