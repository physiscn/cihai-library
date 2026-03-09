export interface Book {
  id: string
  title: string
  author: string | null
  publisher: string | null
  cover: string | null
  word_count: number
  description: string | null
  created_at: string
}

export interface BookListResponse {
  total: number
  books: Book[]
}

export interface ReadingProgress {
  id: string
  book_id: string
  cfi: string
  chapter: string | null
  chapter_index: number
  percentage: number
  last_read_at: string
}

export interface SearchResult {
  book_id: string
  book_title: string
  chapter: string
  highlight: string
}

export interface SearchResponse {
  query: string
  total: number
  results: SearchResult[]
}

export interface Bookmark {
  id: string
  book_id: string
  cfi: string
  chapter: string | null
  text: string | null
  created_at: string
}
