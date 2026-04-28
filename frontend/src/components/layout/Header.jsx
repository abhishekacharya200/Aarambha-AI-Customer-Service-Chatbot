import { APP_NAME } from '../../config/constants'
import { useSession } from '../../hooks/useSession'
import { useUIStore } from '../../store/uiStore'

export function Header() {
  const { sessionId, endSession } = useSession()
  const toggleSidebar = useUIStore(s => s.toggleSidebar)

  return (
    <header className="shell-surface relative z-10 flex h-16 flex-shrink-0 items-center justify-between rounded-2xl px-4 md:h-[4.5rem] md:px-6">
      <div className="flex items-center gap-3">
        <button onClick={toggleSidebar} className="btn-ghost focus-ring-brand -ml-1 p-2">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/>
          </svg>
        </button>
        <div className="flex items-center gap-2">
          <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-gradient-to-br from-brand-500 to-brand-700 text-white shadow-lg shadow-emerald-900/20">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="2">
              <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
            </svg>
          </div>
          <div>
            <p className="text-sm font-semibold text-slate-900 md:text-base">{APP_NAME}</p>
            <p className="text-xs font-medium text-emerald-600">Online</p>
          </div>
        </div>
      </div>

      <div className="flex items-center gap-2">
        {sessionId && (
          <button
            onClick={endSession}
            className="btn-ghost focus-ring-brand gap-1.5 text-xs"
          >
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M18 6L6 18M6 6l12 12"/>
            </svg>
            New chat
          </button>
        )}
        <a href="/admin" className="btn-ghost focus-ring-brand text-xs">
          Analytics
        </a>
      </div>
    </header>
  )
}
