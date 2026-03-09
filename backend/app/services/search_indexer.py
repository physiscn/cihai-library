"""
全文搜索索引服务
使用 SQLite FTS5 实现全文搜索
"""
import os
import sqlite3
from typing import List, Dict
from sqlalchemy.orm import Session

from app.database import SessionLocal, Book
from app.services.epub_parser import EPUBParser


class SearchIndexer:
    """全文搜索索引器"""
    
    def __init__(self):
        self.db_path = os.path.join(
            os.path.dirname(__file__), 
            '..', '..', 'data', 'search.db'
        )
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        self._init_fts_table()
    
    def _init_fts_table(self):
        """初始化 FTS5 全文索引表"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建 FTS5 虚拟表
        cursor.execute('''
            CREATE VIRTUAL TABLE IF NOT EXISTS book_content 
            USING fts5(
                book_id,
                book_title,
                chapter,
                content,
                tokenize='unicode61'
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def build_index(self) -> Dict:
        """构建全文索引"""
        db = SessionLocal()
        parser = EPUBParser()
        
        try:
            books = db.query(Book).all()
            indexed = 0
            errors = []
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # 清空旧索引
            cursor.execute("DELETE FROM book_content")
            
            for book in books:
                try:
                    # 解析 epub 获取章节内容
                    metadata = parser.parse(book.file_path)
                    
                    for chapter in metadata.get('chapters', []):
                        # 获取完整章节内容
                        content = parser.get_chapter_content(
                            book.file_path, 
                            chapter['href']
                        )
                        
                        # 提取纯文本
                        from bs4 import BeautifulSoup
                        soup = BeautifulSoup(content, 'lxml')
                        text = soup.get_text()
                        
                        # 插入索引
                        cursor.execute('''
                            INSERT INTO book_content 
                            (book_id, book_title, chapter, content)
                            VALUES (?, ?, ?, ?)
                        ''', (
                            book.id,
                            book.title,
                            chapter.get('title', ''),
                            text
                        ))
                    
                    indexed += 1
                except Exception as e:
                    errors.append(f"{book.title}: {str(e)}")
            
            conn.commit()
            conn.close()
            
            return {
                "indexed": indexed,
                "errors": errors
            }
        finally:
            db.close()
    
    def search(self, query: str, limit: int = 20) -> List[Dict]:
        """
        全文搜索
        
        Args:
            query: 搜索关键词
            limit: 返回结果数量
        
        Returns:
            搜索结果列表
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # FTS5 搜索
        cursor.execute('''
            SELECT 
                book_id, 
                book_title, 
                chapter, 
                snippet(book_content, 3, '【', '】', '...', 30) as highlight
            FROM book_content
            WHERE book_content MATCH ?
            ORDER BY rank
            LIMIT ?
        ''', (query, limit))
        
        results = []
        for row in cursor.fetchall():
            results.append({
                'book_id': row[0],
                'book_title': row[1],
                'chapter': row[2],
                'highlight': row[3]
            })
        
        conn.close()
        return results
