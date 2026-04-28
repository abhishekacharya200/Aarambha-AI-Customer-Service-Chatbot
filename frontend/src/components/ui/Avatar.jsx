export function Avatar({ name = 'Bot', size = 'md', className = '' }) {
  const sizes = { sm: 'w-7 h-7 text-xs', md: 'w-9 h-9 text-sm', lg: 'w-11 h-11 text-base' }
  const initials = name.split(' ').map(w => w[0]).join('').slice(0, 2).toUpperCase()
  return (
    <div className={`${sizes[size]} flex flex-shrink-0 items-center justify-center rounded-full border border-emerald-900/10 bg-gradient-to-br from-emerald-100 to-white text-brand-700 font-semibold shadow-sm ${className}`}>
      {initials}
    </div>
  )
}
