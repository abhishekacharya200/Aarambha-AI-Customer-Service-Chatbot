import { create } from 'zustand'

export const useUIStore = create((set) => ({
  sidebarOpen: false,
  toasts: [],

  toggleSidebar: () => set(state => ({ sidebarOpen: !state.sidebarOpen })),
  setSidebar: (open) => set({ sidebarOpen: open }),

  addToast: (message, type = 'info') =>
    set(state => ({
      toasts: [...state.toasts, { id: Date.now(), message, type }],
    })),

  removeToast: (id) =>
    set(state => ({ toasts: state.toasts.filter(t => t.id !== id) })),
}))
