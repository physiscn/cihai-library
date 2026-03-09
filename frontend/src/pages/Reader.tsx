import { useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { ReactReader } from 'react-reader'
import { useAppStore } from '../stores/appStore'
import { bookApi, readingApi } from '../api'
import type { Book, ReadingProgress } from '../types'

function Reader() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const { readerSettings, setReaderSettings } = useAppStore()
  
  const [book, setBook] = useState<Book | null>(null)
  const [location, setLocation] = useState<string | number>(0)
  const [showSettings, setShowSettings] = useState(false)
  const [showBookmarks, setShowBookmarks] = useState(false)
  const [bookmarks, setBookmarks] = useState<any[]>([])
  
  const renditionRef = useRef<any>(null)

  useEffect(() => {
    if (id) {
      loadBook()
      loadProgress()
      loadBookmarks()
    }
  }, [id])

  const loadBook = async () => {
    try {
      const res = await bookApi.get(id!)
      setBook(res)
    } catch (error) {
      console.error('加载书籍失败:', error)
    }
  }

  const loadProgress = async () => {
    try {
      const progress: ReadingProgress = await readingApi.getProgress(id!)
      setLocation(progress.cfi)
    } catch (error) {
      // 没有阅读记录，从头开始
      setLocation(0)
    }
  }

  const loadBookmarks = async () => {
    try {
      const res = await readingApi.getBookmarks(id!)
      setBookmarks(res)
    } catch (error) {
      console.error('加载书签失败:', error)
    }
  }

  const handleLocationChange = async (cfi: string) => {
    setLocation(cfi)
    
    // 保存阅读进度
    try {
      await readingApi.updateProgress({
        book_id: id!,
        cfi: cfi,
        percentage: 0, // TODO: 计算实际百分比
      })
    } catch (error) {
      console.error('保存进度失败:', error)
    }
  }

  const addBookmark = async () => {
    if (!renditionRef.current) return
    
    const cfi = renditionRef.current.currentLocation().start.cfi
    try {
      await readingApi.createBookmark({
        book_id: id!,
        cfi: cfi,
      })
      loadBookmarks()
      alert('书签已添加')
    } catch (error) {
      console.error('添加书签失败:', error)
    }
  }

  const jumpToBookmark = (cfi: string) => {
    setLocation(cfi)
    setShowBookmarks(false)
  }

  const getFontSize = () => {
    const sizes = {
      sm: '14px',
      md: '18px',
      lg: '22px',
      xl: '26px',
    }
    return sizes[readerSettings.fontSize]
  }

  if (!book) {
    return (
      <div className="flex items-center justify-center h-screen">
        <div>加载中...</div>
      </div>
    )
  }

  return (
    <div className="h-screen flex flex-col">
      {/* 顶部工具栏 */}
      <div className="flex items-center justify-between px-4 py-2 border-b"
           style={{ borderColor: readerSettings.theme === 'dark' ? '#333' : '#e5e5e5' }}>
        <button onClick={() => navigate('/')} className="text-xl">
          ← 返回
        </button>
        
        <div className="font-medium truncate max-w-[200px]">
          {book.title}
        </div>
        
        <div className="flex gap-2">
          <button onClick={addBookmark} className="px-3 py-1 rounded border">
            🔖
          </button>
          <button onClick={() => setShowBookmarks(!showBookmarks)} className="px-3 py-1 rounded border">
            📑
          </button>
          <button onClick={() => setShowSettings(!showSettings)} className="px-3 py-1 rounded border">
            ⚙️
          </button>
        </div>
      </div>

      {/* 书签列表 */}
      {showBookmarks && bookmarks.length > 0 && (
        <div className="border-b p-2 max-h-48 overflow-y-auto">
          {bookmarks.map((bm) => (
            <div
              key={bm.id}
              onClick={() => jumpToBookmark(bm.cfi)}
              className="p-2 rounded cursor-pointer hover:bg-gray-100 dark:hover:bg-gray-800"
            >
              <div className="text-sm">{bm.chapter || '书签'}</div>
              <div className="text-xs opacity-60">{bm.created_at}</div>
            </div>
          ))}
        </div>
      )}

      {/* 设置面板 */}
      {showSettings && (
        <div className="border-b p-4">
          {/* 字体大小 */}
          <div className="mb-4">
            <div className="text-sm font-medium mb-2">字体大小</div>
            <div className="flex gap-2">
              {(['sm', 'md', 'lg', 'xl'] as const).map((size) => (
                <button
                  key={size}
                  onClick={() => setReaderSettings({ fontSize: size })}
                  className={`px-3 py-1 rounded ${
                    readerSettings.fontSize === size 
                      ? 'bg-blue-500 text-white' 
                      : 'border'
                  }`}
                >
                  {size === 'sm' ? '小' : size === 'md' ? '中' : size === 'lg' ? '大' : '特大'}
                </button>
              ))}
            </div>
          </div>

          {/* 主题 */}
          <div>
            <div className="text-sm font-medium mb-2">阅读主题</div>
            <div className="flex gap-2">
              {(['white', 'sepia', 'dark'] as const).map((theme) => (
                <button
                  key={theme}
                  onClick={() => setReaderSettings({ theme })}
                  className={`px-3 py-1 rounded ${
                    readerSettings.theme === theme 
                      ? 'ring-2 ring-blue-500' 
                      : ''
                  }`}
                  style={{
                    backgroundColor: theme === 'dark' ? '#1a1a2e' : 
                                   theme === 'sepia' ? '#f8f1e3' : '#fff',
                    color: theme === 'dark' ? '#fff' : '#333',
                  }}
                >
                  {theme === 'white' ? '默认' : theme === 'sepia' ? '护眼' : '夜间'}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* EPUB 阅读器 */}
      <div className="flex-1">
        <ReactReader
          url={`/api/books/${id}/file`}
          location={location}
          locationChanged={handleLocationChange}
          getRendition={(rendition) => {
            renditionRef.current = rendition
            rendition.themes.fontSize(getFontSize())
            rendition.themes.override('background', 
              readerSettings.theme === 'dark' ? '#1a1a2e' : 
              readerSettings.theme === 'sepia' ? '#f8f1e3' : '#ffffff'
            )
          }}
        />
      </div>
    </div>
  )
}

export default Reader
