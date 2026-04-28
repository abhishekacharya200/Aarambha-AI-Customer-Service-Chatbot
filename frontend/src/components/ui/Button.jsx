import { cn } from '../../utils/cn'

export function Button({ children, variant = 'primary', size = 'md', className = '', disabled, onClick, type = 'button' }) {
  const variants = {
    primary: 'btn-primary',
    ghost:   'btn-ghost',
    danger:  'flex items-center gap-2 rounded-xl px-4 py-2.5 text-sm font-medium bg-red-500 text-white hover:bg-red-600 active:scale-95 transition-all disabled:opacity-50',
  }
  const sizes = { sm: 'text-xs px-3 py-1.5', md: '', lg: 'text-base px-5 py-3' }
  return (
    <button
      type={type}
      disabled={disabled}
      onClick={onClick}
      className={cn(variants[variant], sizes[size], className)}
    >
      {children}
    </button>
  )
}
