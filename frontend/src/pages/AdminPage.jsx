import { AppShell } from '../components/layout/AppShell'
import { AnalyticsDashboard } from '../components/admin/AnalyticsDashboard'

export default function AdminPage() {
  return (
    <AppShell>
      <div className="mx-auto max-w-6xl p-4 md:p-6">
        <div className="mb-6 rounded-2xl border border-emerald-900/10 bg-white/80 px-4 py-4 shadow-sm backdrop-blur-sm md:px-6 md:py-5">
          <p className="text-xs uppercase tracking-[0.2em] text-emerald-700/80">Control Room</p>
          <h1 className="mt-1 text-2xl font-semibold text-slate-900">Analytics Dashboard</h1>
          <p className="mt-1 text-sm text-slate-600">Live stats and intent trends from your chatbot backend.</p>
        </div>
        <AnalyticsDashboard />
      </div>
    </AppShell>
  )
}
