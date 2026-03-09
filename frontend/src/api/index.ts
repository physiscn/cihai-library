import axios from 'axios'
import type { BookListResponse, ReadingProgress, SearchResponse, Bookmark } from '../types'

const api = axios.create({
  baseURL: '/api',
})

export const bookApi = {
  // 获取书籍列表
  list: async (skip = 0, limit = 20): Promise<BookListResponse> => {
    const res = await api.get('/books', { params: { skip, limit } })
    return res.data
  },
  
  // 获取单本书籍
  get: async (bookId: string) => {
    const res = await api.get(`/books/${bookId}`)
    return res.data
  },
  
  // 导入书籍
  import: async () => {
    const res = await api.post('/books/import')
    return res.data
  },
}

export const readingApi = {
  // 获取阅读进度
  getProgress: async (bookId: string): Promise<ReadingProgress> => {
    const res = await api.get(`/reading/progress/${bookId}`)
    return res.data
  },
  
  // 更新阅读进度
  updateProgress: async (data: {
    book_id: string
    cfi: string
    chapter?: string
    chapter_index?: number
    percentage?: number
  }) => {
    const res = await api.post('/reading/progress', data)
    return res.data
  },
  
  // 获取书签
  getBookmarks: async (bookId: string): Promise<Bookmark[]> => {
    const res = await api.get(`/reading/bookmarks/${bookId}`)
    return res.data
  },
  
  // 创建书签
  createBookmark: async (data: {
    book_id: string
    cfi: string
    chapter?: string
    text?: string
  }) => {
    const res = await api.post('/reading/bookmarks', data)
    return res.data
  },
  
  // 删除书签
  deleteBookmark: async (bookmarkId: string) => {
    const res = await api.delete(`/reading/bookmarks/${bookmarkId}`)
    return res.data
  },
}

export const searchApi = {
  // 全文搜索
  search: async (query: string, limit = 20): Promise<SearchResponse> => {
    const res = await api.get('/search', { params: { q: query, limit } })
    return res.data
  },
  
  // 构建索引
  buildIndex: async () => {
    const res = await api.post('/search/index')
    return res.data
  },
}
