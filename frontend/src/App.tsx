import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import { useAppStore } from './stores/appStore'
import BookList from './pages/BookList'
import Reader from './pages/Reader'
import Search from './pages/Search'
import './index.css'

function App() {
  const { readerSettings } = useAppStore()
  
  return (
    <BrowserRouter>
      <div className={`min-h-screen theme-${readerSettings.theme}`} 
           style={{ 
             backgroundColor: readerSettings.theme === 'dark' ? '#1a1a2e' : 
                            readerSettings.theme === 'sepia' ? '#f8f1e3' : '#ffffff',
             color: readerSettings.theme === 'dark' ? '#e0e0e0' : 
                   readerSettings.theme === 'sepia' ? '#5c4b37' : '#333333'
           }}>
        {/* 导航栏 */}
        <nav className="sticky top-0 z-50 border-b px-4 py-3 backdrop-blur-sm"
             style={{ 
               backgroundColor: readerSettings.theme === 'dark' ? 'rgba(26,26,46,0.95)' : 
                              readerSettings.theme === 'sepia' ? 'rgba(248,241,227,0.95)' : 'rgba(255,255,255,0.95)',
               borderColor: readerSettings.theme === 'dark' ? '#333' : '#e5e5e5'
             }}>
          <div className="max-w-4xl mx-auto flex items-center justify-between">
            <Link to="/" className="text-xl font-bold">
              📚 辞海文库
            </Link>
            <Link to="/search" className="px-3 py-1 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800">
              🔍 搜索
            </Link>
          </div>
        </nav>
        
        {/* 页面内容 */}
        <main className="max-w-4xl mx-auto">
          <Routes>
            <Route path="/" element={<BookList />} />
            <Route path="/book/:id" element={<Reader />} />
            <Route path="/search" element={<Search />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App
