import { INTENT_COLORS, INTENT_LABELS } from '../../config/constants'
import { cn } from '../../utils/cn'

export function IntentBadge({ intent }) {
  if (!intent || intent === 'OutOfScope') return null
  return (
    <span className={cn('inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium', INTENT_COLORS[intent] || 'bg-slate-100 text-slate-600')}>
      {INTENT_LABELS[intent] || intent}
    </span>
  )
}
