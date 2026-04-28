import { Link } from 'react-router-dom'

export default function NotFound() {
  return (
    <div className="flex h-screen flex-col items-center justify-center gap-4 px-6 text-center shell-grid">
      <div className="rounded-3xl border border-emerald-900/10 bg-white/80 px-10 py-10 shadow-xl backdrop-blur-sm">
        <p className="text-6xl font-bold text-emerald-200">404</p>
        <p className="mt-3 text-slate-700">Page not found</p>
        <Link to="/" className="btn-primary mt-5">Go to chat</Link>
      </div>
    </div>
  )
}
