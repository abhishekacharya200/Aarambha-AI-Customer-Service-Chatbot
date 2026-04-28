export function EscalationBanner() {
  return (
    <div className="mx-4 mb-2 flex items-center gap-3 rounded-xl border border-amber-300/60 bg-gradient-to-r from-amber-50 to-orange-50 px-4 py-3 animate-slide-up md:mx-6">
      <div className="flex h-8 w-8 flex-shrink-0 items-center justify-center rounded-full bg-amber-100 text-amber-700">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>
          <path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>
        </svg>
      </div>
      <div>
        <p className="text-sm font-semibold text-amber-900">Connecting you to a human agent</p>
        <p className="mt-0.5 text-xs text-amber-700">A support ticket has been created. We'll be in touch shortly.</p>
      </div>
    </div>
  )
}
