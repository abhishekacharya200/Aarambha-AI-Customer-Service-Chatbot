import { useAnalytics } from '../../hooks/useAnalytics'
import { MetricCard } from './MetricCard'
import { IntentChart } from './IntentChart'
import { formatLatency } from '../../utils/formatters'

export function AnalyticsDashboard() {
  const { data, isLoading, error } = useAnalytics()

  if (error) {
    return (
      <div className="rounded-xl border border-red-300/60 bg-red-50/80 px-4 py-3 text-sm text-red-700">
        Failed to load analytics. Is the backend running?
      </div>
    )
  }

  return (
    <div className="flex flex-col gap-6">
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <MetricCard label="Total sessions" value={data?.total_sessions} loading={isLoading} />
        <MetricCard label="Total messages" value={data?.total_messages} loading={isLoading} />
        <MetricCard label="Escalations" value={data?.escalations} loading={isLoading} />
        <MetricCard
          label="Avg latency"
          value={data?.avg_latency_ms ? formatLatency(data.avg_latency_ms) : null}
          loading={isLoading}
        />
      </div>
      <IntentChart data={data?.top_intents || []} />
    </div>
  )
}
