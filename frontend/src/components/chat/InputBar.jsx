import { useState, useRef, useCallback } from 'react'
import { isValidMessage } from '../../utils/validators'

export function InputBar({ onSend, disabled }) {
  const [value, setValue] = useState('')
  const textareaRef = useRef(null)

  const handleSend = useCallback(() => {
    if (!isValidMessage(value) || disabled) return
    onSend(value.trim())
    setValue('')
    textareaRef.current?.focus()
  }, [value, disabled, onSend])

  const handleKeyDown = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }

  const canSend = isValidMessage(value) && !disabled

  return (
    <div className="border-t border-emerald-900/10 bg-white/55 px-4 py-3 backdrop-blur-sm md:px-6">
      <div className="flex items-end gap-3 rounded-2xl border border-emerald-900/15 bg-white/80 p-2 shadow-[0_8px_20px_rgba(16,24,40,0.06)] transition-all focus-within:border-brand-500 focus-within:ring-2 focus-within:ring-brand-500/20">
        <textarea
          ref={textareaRef}
          value={value}
          onChange={e => setValue(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Type a message... (Enter to send)"
          rows={1}
          disabled={disabled}
          className="max-h-32 flex-1 resize-none bg-transparent px-2 py-1 text-sm text-slate-900 placeholder-slate-500 focus:outline-none"
          style={{ height: 'auto', minHeight: '36px' }}
          onInput={e => {
            e.target.style.height = 'auto'
            e.target.style.height = e.target.scrollHeight + 'px'
          }}
        />
        <button
          onClick={handleSend}
          disabled={!canSend}
          className="flex h-10 w-10 flex-shrink-0 items-center justify-center rounded-xl bg-gradient-to-br from-brand-500 to-brand-700 text-white transition-all hover:brightness-105 active:scale-95 disabled:cursor-not-allowed disabled:opacity-40"
        >
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round">
            <line x1="22" y1="2" x2="11" y2="13"/>
            <polygon points="22 2 15 22 11 13 2 9 22 2"/>
          </svg>
        </button>
      </div>
      <p className="mt-1.5 text-center text-xs text-slate-500">
        Shift+Enter for new line · Enter to send
      </p>
    </div>
  )
}
