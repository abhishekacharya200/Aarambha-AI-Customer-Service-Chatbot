export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api/v1'
export const WS_BASE_URL  = import.meta.env.VITE_WS_BASE_URL  || 'ws://127.0.0.1:8000/ws'
export const APP_NAME     = import.meta.env.VITE_APP_NAME     || 'CustomerBot'

export const QUICK_REPLIES = [
  'Track my order',
  'Request a refund',
  'Cancel my order',
  'Talk to a human',
]

export const INTENT_LABELS = {
  TrackOrder:    'Track Order',
  CancelOrder:   'Cancel Order',
  RefundRequest: 'Refund',
  FAQ:           'FAQ',
  Escalate:      'Escalate',
  Greeting:      'Greeting',
  OutOfScope:    'Other',
}

export const INTENT_COLORS = {
  TrackOrder:    'bg-blue-100 text-blue-700',
  CancelOrder:   'bg-red-100 text-red-700',
  RefundRequest: 'bg-amber-100 text-amber-700',
  FAQ:           'bg-cyan-100 text-cyan-700',
  Escalate:      'bg-rose-100 text-rose-700',
  Greeting:      'bg-green-100 text-green-700',
  OutOfScope:    'bg-slate-100 text-slate-600',
}

export const SESSION_KEY = 'chatbot_session_id'
export const PLATFORM    = 'web'
