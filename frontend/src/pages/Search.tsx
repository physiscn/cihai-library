import { useState } from 'react'
import { searchApi } from '../api'
import type { SearchResult } from '../types'

function Search() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState<SearchResult[]>([])
  const [searching, setSearching] = useState(false)
  const [searched, setSearched] = useState(false)

  const handleSearch = async () => {
    if (!query.trim()) return
    
    setSearching(true)
    try {
      const res = await searchApi.search(query)
      setResults(res.results)
      setSearched(true)
    } catch (error) {
      console.error('搜索失败:', error)
      alert('搜索失败，请确保后端已启动并已构建索引')
    } finally {
      setSearching(false)
    }
  }

  const handleBuildIndex = async () => {
    try {
      const res = await searchApi.buildIndex()
      alert(`索引构建完成：${res.indexed} 本书`)
    } catch (error) {
      console.error('构建索引失败:', error)
      alert('构建索引失败')
    }
  }

  return (
    <div className="p-4">
      <h1 className="text-2xl font-bold mb-6">全文搜索</h1>
      
      {/* 搜索框 */}
      <div className="flex gap-2 mb-4">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
          placeholder="输入关键词搜索..."
          className="flex-1 px-4 py-2 rounded-lg border focus:outline-none focus:ring-2 focus:ring-blue-500"
        />
        <button
          onClick={handleSearch}
          disabled={searching}
          className="px-6 py-2 bg-blue-500 text-white rounded-lg hover:bg-blue-600 disabled:opacity-50"
        >
          {searching ? '搜索中...' : '搜索'}
        </button>
      </div>

      {/* 构建索引按钮 */}
      <div className="mb-6">
        <button
          onClick={handleBuildIndex}
          className="text-sm text-blue-500 hover:underline"
        >
          🔄 重新构建搜索索引
        </button>
      </div>

      {/* 搜索结果 */}
      {searched && (
        <div>
          <div className="text-sm opacity-60 mb-4">
            找到 {results.length} 个结果
          </div>
          
          {results.length === 0 ? (
            <div className="text-center py-12 opacity-60">
              没有找到相关内容
            </div>
          ) : (
            <div className="space-y-4">
              {results.map((result, index) => (
                <div
                  key={index}
                  className="p-4 rounded-lg border hover:shadow transition-shadow cursor-pointer"
                  onClick={() => {
                    // TODO: 跳转到阅读器并定位
                    window.location.href = `/book/${result.book_id}`
                  }}
                >
                  <div className="font-medium mb-1">{result.book_title}</div>
                  <div className="text-sm opacity-60 mb-2">{result.chapter}</div>
                  <div 
                    className="text-sm"
                    dangerouslySetInnerHTML={{ 
                      __html: result.highlight 
                    }}
                  />
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default Search
