import { useUIStore } from '../../store/uiStore'
import { useSessionStore } from '../../store/sessionStore'
import { useChatStore } from '../../store/chatStore'
import { APP_NAME } from '../../config/constants'

export function Sidebar() {
  const { sidebarOpen, setSidebar } = useUIStore()
  const sessionId = useSessionStore(s => s.sessionId)
  const { messages, clearMessages } = useChatStore()

  if (!sidebarOpen) return null

  return (
    <>
      <div
        className="fixed inset-0 z-30 bg-slate-950/35 backdrop-blur-sm"
        onClick={() => setSidebar(false)}
      />
      <aside className="fixed left-0 top-0 z-40 flex h-full w-72 flex-col border-r border-emerald-900/10 bg-gradient-to-b from-white/90 to-emerald-50/80 shadow-2xl shadow-slate-900/20 backdrop-blur-md animate-fade-in">
        <div className="flex h-16 items-center justify-between border-b border-emerald-900/10 px-4">
          <div>
            <p className="text-xs uppercase tracking-[0.24em] text-emerald-700/80">Workspace</p>
            <p className="text-sm font-semibold text-slate-900">{APP_NAME}</p>
          </div>
          <button onClick={() => setSidebar(false)} className="btn-ghost focus-ring-brand p-1.5">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M18 6L6 18M6 6l12 12"/>
            </svg>
          </button>
        </div>

        <div className="flex flex-1 flex-col gap-4 p-4">
          <div className="rounded-xl border border-emerald-900/10 bg-white/80 p-3">
            <p className="mb-1 text-xs font-medium text-slate-500">Session ID</p>
            <p className="font-mono text-xs text-slate-700 break-all">
              {sessionId || 'No active session'}
            </p>
          </div>

          <div className="rounded-xl border border-emerald-900/10 bg-gradient-to-br from-emerald-50 to-white p-3">
            <p className="mb-1 text-xs font-medium text-slate-500">Messages</p>
            <p className="text-2xl font-semibold text-slate-900">{messages.length}</p>
          </div>

          <button
            onClick={() => { clearMessages(); setSidebar(false) }}
            className="btn-ghost focus-ring-brand justify-start gap-2 text-sm text-red-600 hover:bg-red-50"
          >
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <polyline points="3 6 5 6 21 6"/><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a1 1 0 0 1 1-1h4a1 1 0 0 1 1 1v2"/>
            </svg>
            Clear conversation
          </button>
        </div>

        <div className="border-t border-emerald-900/10 p-4">
          <a href="/admin" className="btn-primary focus-ring-brand w-full justify-start gap-2 text-sm">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <rect x="3" y="3" width="7" height="7"/><rect x="14" y="3" width="7" height="7"/>
              <rect x="14" y="14" width="7" height="7"/><rect x="3" y="14" width="7" height="7"/>
            </svg>
            Analytics dashboard
          </a>
        </div>
      </aside>
    </>
  )
}
