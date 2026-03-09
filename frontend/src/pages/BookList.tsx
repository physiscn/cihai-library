import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { bookApi } from '../api'
import type { Book } from '../types'

function BookList() {
  const [books, setBooks] = useState<Book[]>([])
  const [loading, setLoading] = useState(true)
  const [importing, setImporting] = useState(false)

  useEffect(() => {
    loadBooks()
  }, [])

  const loadBooks = async () => {
    try {
      const res = await bookApi.list(0, 100)
      setBooks(res.books)
    } catch (error) {
      console.error('加载书籍失败:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleImport = async () => {
    setImporting(true)
    try {
      const res = await bookApi.import()
      alert(`成功导入 ${res.imported} 本书`)
      loadBooks()
    } catch (error) {
      console.error('导入失败:', error)
      alert('导入失败，请确保后端已启动')
    } finally {
      setImporting(false)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-lg">加载中...</div>
      </div>
    )
  }

  return (
    <div className="p-4">
      {/* 操作栏 */}
      <div className="mb-6 flex items-center justify-between">
        <h1 className="text-2xl font-bold">我的书库</h1>
        <button
          onClick={handleImport}
          disabled={importing}
          className="px-4 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:opacity-50"
        >
          {importing ? '导入中...' : '📥 导入书籍'}
        </button>
      </div>

      {/* 书籍列表 */}
      {books.length === 0 ? (
        <div className="text-center py-12">
          <div className="text-6xl mb-4">📚</div>
          <p className="text-lg opacity-60 mb-4">书库为空</p>
          <p className="text-sm opacity-40">将 epub 文件放入 books 文件夹，然后点击"导入书籍"</p>
        </div>
      ) : (
        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-4">
          {books.map((book) => (
            <Link
              key={book.id}
              to={`/book/${book.id}`}
              className="group rounded-lg overflow-hidden border hover:shadow-lg transition-shadow"
            >
              {/* 封面 */}
              <div className="aspect-[3/4] bg-gradient-to-br from-blue-400 to-purple-500 flex items-center justify-center">
                {book.cover ? (
                  <img 
                    src={book.cover} 
                    alt={book.title}
                    className="w-full h-full object-cover"
                  />
                ) : (
                  <span className="text-4xl text-white/80">📖</span>
                )}
              </div>
              
              {/* 书籍信息 */}
              <div className="p-3">
                <h3 className="font-medium text-sm line-clamp-2 group-hover:text-blue-500">
                  {book.title}
                </h3>
                {book.author && (
                  <p className="text-xs opacity-60 mt-1">{book.author}</p>
                )}
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}

export default BookList
