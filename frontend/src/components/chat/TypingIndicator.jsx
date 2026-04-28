import { Avatar } from '../ui/Avatar'

export function TypingIndicator() {
  return (
    <div className="flex items-end gap-2 animate-fade-in">
      <Avatar name="Bot" size="sm" />
      <div className="chat-bubble-bot flex items-center gap-1.5 py-3">
        {[0, 0.2, 0.4].map((delay, i) => (
          <span
            key={i}
            className="h-2 w-2 rounded-full bg-emerald-400/80 animate-pulse-dot"
            style={{ animationDelay: `${delay}s` }}
          />
        ))}
      </div>
    </div>
  )
}
