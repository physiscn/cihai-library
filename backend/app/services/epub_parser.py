"""
EPUB 解析服务
"""
import os
import zipfile
from typing import Dict, Optional
from ebooklib import epub
from bs4 import BeautifulSoup


class EPUBParser:
    """EPUB 文件解析器"""
    
    def parse(self, file_path: str) -> Dict:
        """
        解析 EPUB 文件，提取元数据和内容
        
        Returns:
            {
                'title': str,
                'author': str,
                'publisher': str,
                'description': str,
                'cover': str,  # 封面图片路径
                'word_count': int,
                'chapters': list  # 章节列表
            }
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"文件不存在: {file_path}")
        
        book = epub.read_epub(file_path)
        
        # 提取元数据
        metadata = {
            'title': self._get_metadata(book, 'title'),
            'author': self._get_metadata(book, 'creator'),
            'publisher': self._get_metadata(book, 'publisher'),
            'description': self._get_metadata(book, 'description'),
            'cover': self._extract_cover(book, file_path),
            'word_count': 0,
            'chapters': []
        }
        
        # 提取章节
        chapters = []
        total_words = 0
        
        for item in book.get_items():
            if item.get_type() == 9:  # ITEM_DOCUMENT
                content = item.get_content()
                soup = BeautifulSoup(content, 'lxml')
                text = soup.get_text()
                word_count = len(text)
                total_words += word_count
                
                chapters.append({
                    'id': item.get_id(),
                    'href': item.get_name(),
                    'title': self._get_chapter_title(soup),
                    'word_count': word_count,
                    'content': text[:500]  # 预览文本
                })
        
        metadata['word_count'] = total_words
        metadata['chapters'] = chapters
        
        return metadata
    
    def _get_metadata(self, book, field: str) -> str:
        """获取元数据字段"""
        try:
            values = book.get_metadata('DC', field)
            if values:
                return values[0][0] if values[0] else ''
        except:
            pass
        return ''
    
    def _extract_cover(self, book, file_path: str) -> Optional[str]:
        """提取封面图片"""
        # 尝试从元数据获取封面
        cover_id = None
        try:
            for item in book.get_items():
                if 'cover' in item.get_id().lower():
                    cover_id = item.get_id()
                    break
        except:
            pass
        
        # 提取封面图片
        if cover_id:
            cover_item = book.get_item_with_id(cover_id)
            if cover_item:
                # 保存封面到 static/covers/
                covers_dir = os.path.join(
                    os.path.dirname(__file__), 
                    '..', '..', 'static', 'covers'
                )
                os.makedirs(covers_dir, exist_ok=True)
                
                cover_filename = f"{os.path.basename(file_path)}.jpg"
                cover_path = os.path.join(covers_dir, cover_filename)
                
                with open(cover_path, 'wb') as f:
                    f.write(cover_item.get_content())
                
                return f"/static/covers/{cover_filename}"
        
        return None
    
    def _get_chapter_title(self, soup) -> str:
        """从章节内容提取标题"""
        # 尝试多种标题标签
        for tag in ['h1', 'h2', 'h3', 'title']:
            title_tag = soup.find(tag)
            if title_tag:
                return title_tag.get_text().strip()[:100]
        return ''
    
    def get_content(self, file_path: str) -> str:
        """获取 EPUB 全部文本内容（用于搜索索引）"""
        book = epub.read_epub(file_path)
        
        all_text = []
        for item in book.get_items():
            if item.get_type() == 9:  # ITEM_DOCUMENT
                soup = BeautifulSoup(item.get_content(), 'lxml')
                all_text.append(soup.get_text())
        
        return '\n'.join(all_text)
    
    def get_chapter_content(self, file_path: str, chapter_href: str) -> str:
        """获取指定章节的内容"""
        book = epub.read_epub(file_path)
        
        for item in book.get_items():
            if item.get_name() == chapter_href:
                return item.get_content().decode('utf-8')
        
        return ''
