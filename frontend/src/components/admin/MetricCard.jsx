import { Spinner } from '../ui/Spinner'

export function MetricCard({ label, value, sub, loading }) {
  return (
    <div className="metric-card">
      <p className="mb-1 text-xs font-medium uppercase tracking-wide text-slate-500">{label}</p>
      {loading
        ? <Spinner size="sm" className="mt-2" />
        : <p className="text-2xl font-semibold text-slate-900">{value ?? '-'}</p>
      }
      {sub && <p className="mt-1 text-xs text-slate-500">{sub}</p>}
    </div>
  )
}
