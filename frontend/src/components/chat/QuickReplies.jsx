import { QUICK_REPLIES } from '../../config/constants'

export function QuickReplies({ onSelect }) {
  return (
    <div className="flex flex-wrap gap-2 px-4 pb-3 md:px-6 md:pb-4">
      {QUICK_REPLIES.map(reply => (
        <button
          key={reply}
          onClick={() => onSelect(reply)}
          className="rounded-full border border-emerald-900/20 bg-white/75 px-3 py-1.5 text-xs font-medium text-emerald-800 transition-all hover:-translate-y-0.5 hover:bg-emerald-50 active:scale-95"
        >
          {reply}
        </button>
      ))}
    </div>
  )
}
