import { useEffect } from 'react'
import { useUIStore } from '../../store/uiStore'
import { cn } from '../../utils/cn'

function ToastItem({ toast }) {
  const removeToast = useUIStore(s => s.removeToast)
  useEffect(() => {
    const t = setTimeout(() => removeToast(toast.id), 4000)
    return () => clearTimeout(t)
  }, [toast.id])

  const styles = {
    info:    'bg-blue-50 border-blue-200 text-blue-800',
    success: 'bg-green-50 border-green-200 text-green-800',
    error:   'bg-red-50 border-red-200 text-red-800',
  }

  return (
    <div className={cn('flex items-center gap-3 px-4 py-3 rounded-xl border text-sm animate-slide-up', styles[toast.type] || styles.info)}>
      <span className="flex-1">{toast.message}</span>
      <button onClick={() => removeToast(toast.id)} className="text-current opacity-60 hover:opacity-100">✕</button>
    </div>
  )
}

export function ToastContainer() {
  const toasts = useUIStore(s => s.toasts)
  return (
    <div className="fixed bottom-4 right-4 z-50 flex flex-col gap-2 w-80">
      {toasts.map(t => <ToastItem key={t.id} toast={t} />)}
    </div>
  )
}
