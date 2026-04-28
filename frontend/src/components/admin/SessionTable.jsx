import { formatDate } from '../../utils/formatters'

export function SessionTable({ sessions = [] }) {
  if (sessions.length === 0) {
    return <p className="text-sm text-slate-400 text-center py-8">No sessions yet</p>
  }

  return (
    <div className="overflow-x-auto rounded-xl border border-slate-100">
      <table className="w-full text-sm">
        <thead className="bg-slate-50 border-b border-slate-100">
          <tr>
            {['Session ID', 'Platform', 'User', 'Created', 'Status'].map(h => (
              <th key={h} className="px-4 py-3 text-left text-xs font-semibold text-slate-500 uppercase tracking-wider">{h}</th>
            ))}
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-slate-50">
          {sessions.map(s => (
            <tr key={s.id} className="hover:bg-slate-50 transition-colors">
              <td className="px-4 py-3 font-mono text-xs text-slate-600">{s.id.slice(0, 8)}…</td>
              <td className="px-4 py-3 capitalize text-slate-700">{s.platform}</td>
              <td className="px-4 py-3 text-slate-600">{s.external_user_id || '—'}</td>
              <td className="px-4 py-3 text-slate-500">{formatDate(s.created_at)}</td>
              <td className="px-4 py-3">
                <span className={`inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium ${s.is_active ? 'bg-green-100 text-green-700' : 'bg-slate-100 text-slate-500'}`}>
                  {s.is_active ? 'Active' : 'Closed'}
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
