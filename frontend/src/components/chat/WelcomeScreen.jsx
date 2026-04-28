import { APP_NAME } from '../../config/constants'

export function WelcomeScreen() {
  return (
    <div className="flex h-full animate-fade-in flex-col items-center justify-center gap-4 px-8 text-center">
      <div className="flex h-16 w-16 items-center justify-center rounded-2xl bg-gradient-to-br from-brand-500 to-brand-700 text-white shadow-lg shadow-emerald-800/20">
        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="white" strokeWidth="1.5">
          <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
        </svg>
      </div>
      <div>
        <h2 className="text-lg font-semibold text-slate-900">{APP_NAME}</h2>
        <p className="mt-1 max-w-xs text-sm text-slate-600">
          Ask me about your orders, returns, refunds, or anything else. I'm here to help.
        </p>
      </div>
      <div className="mt-2 rounded-xl border border-emerald-900/10 bg-white/75 px-4 py-3 text-left text-xs text-slate-600 shadow-sm">
        <p>Try: "Where is my order #12345?"</p>
        <p>Try: "How do I return an item?"</p>
      </div>
    </div>
  )
}
