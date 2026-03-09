import { create } from 'zustand'
import { persist } from 'zustand/middleware'

interface ReaderSettings {
  theme: 'white' | 'sepia' | 'dark'
  fontSize: 'sm' | 'md' | 'lg' | 'xl'
}

interface AppState {
  // 阅读器设置
  readerSettings: ReaderSettings
  setReaderSettings: (settings: Partial<ReaderSettings>) => void
  
  // 当前阅读的书籍
  currentBookId: string | null
  setCurrentBook: (bookId: string | null) => void
}

export const useAppStore = create<AppState>()(
  persist(
    (set) => ({
      readerSettings: {
        theme: 'white',
        fontSize: 'md',
      },
      setReaderSettings: (settings) =>
        set((state) => ({
          readerSettings: { ...state.readerSettings, ...settings }
        })),
      
      currentBookId: null,
      setCurrentBook: (bookId) => set({ currentBookId: bookId }),
    }),
    {
      name: 'cihai-storage',
    }
  )
)
