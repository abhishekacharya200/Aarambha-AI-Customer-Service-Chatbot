import { Header } from './Header'
import { Sidebar } from './Sidebar'
import { ToastContainer } from '../ui/Toast'

export function AppShell({ children }) {
  return (
    <div className="relative flex h-screen flex-col overflow-hidden shell-grid px-3 pb-3 pt-3 md:px-6 md:pb-6 md:pt-5">
      <div className="ambient-orb h-48 w-48 bg-emerald-200 -top-12 -left-8" />
      <div className="ambient-orb h-56 w-56 bg-amber-200 top-8 -right-12" style={{ animationDelay: '1.4s' }} />
      <Header />
      <Sidebar />
      <main className="shell-surface relative mt-3 flex-1 overflow-hidden rounded-2xl md:rounded-3xl">
        {children}
      </main>
      <ToastContainer />
    </div>
  )
}
