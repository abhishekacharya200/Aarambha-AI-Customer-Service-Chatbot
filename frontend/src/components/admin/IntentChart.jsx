import { INTENT_COLORS, INTENT_LABELS } from '../../config/constants'

export function IntentChart({ data = [] }) {
  const total = data.reduce((sum, d) => sum + d.count, 0)

  return (
    <div className="card p-4 md:p-5">
      <p className="mb-4 text-sm font-semibold uppercase tracking-[0.12em] text-slate-700">Top intents</p>
      {data.length === 0
        ? <p className="py-4 text-center text-sm text-slate-500">No data yet</p>
        : (
          <div className="flex flex-col gap-3">
            {data.map(item => {
              const pct = total > 0 ? Math.round((item.count / total) * 100) : 0
              const color = INTENT_COLORS[item.intent] || 'bg-slate-100 text-slate-600'
              const bgClass = color.split(' ')[0]
              return (
                <div key={item.intent} className="flex items-center gap-3">
                  <span className={`w-28 rounded-full px-2 py-0.5 text-center text-xs font-medium ${color}`}>
                    {INTENT_LABELS[item.intent] || item.intent}
                  </span>
                  <div className="h-2 flex-1 rounded-full bg-slate-200/80">
                    <div
                      className={`h-2 rounded-full ${bgClass} transition-all`}
                      style={{ width: `${pct}%` }}
                    />
                  </div>
                  <span className="w-8 text-right text-xs text-slate-600">{item.count}</span>
                </div>
              )
            })}
          </div>
        )
      }
    </div>
  )
}
