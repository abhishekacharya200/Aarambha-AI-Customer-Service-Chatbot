import { create } from 'zustand'
import { persist } from 'zustand/middleware'
import { SESSION_KEY } from '../config/constants'

export const useSessionStore = create(
  persist(
    (set, get) => ({
      sessionId: null,
      platform: 'web',

      setSessionId: (id) => set({ sessionId: id }),
      clearSession: () => set({ sessionId: null }),
      getSessionId: () => get().sessionId,
    }),
    { name: SESSION_KEY }
  )
)
