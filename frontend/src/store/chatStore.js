import { create } from 'zustand'

export const useChatStore = create((set, get) => ({
  messages: [],
  isLoading: false,
  escalated: false,
  lastIntent: null,
  error: null,

  addUserMessage: (content) =>
    set(state => ({
      messages: [
        ...state.messages,
        { id: Date.now(), role: 'user', content, timestamp: new Date().toISOString() },
      ],
    })),

  addBotMessage: (content, meta = {}) =>
    set(state => ({
      messages: [
        ...state.messages,
        {
          id: Date.now() + 1,
          role: 'assistant',
          content,
          timestamp: new Date().toISOString(),
          intent: meta.intent || null,
          toolCalls: meta.toolCalls || [],
          latencyMs: meta.latencyMs || null,
        },
      ],
      lastIntent: meta.intent || state.lastIntent,
      escalated: meta.escalated || state.escalated,
    })),

  setLoading: (loading) => set({ isLoading: loading }),
  setError: (error) => set({ error }),
  clearError: () => set({ error: null }),
  clearMessages: () => set({ messages: [], escalated: false, lastIntent: null }),
}))
