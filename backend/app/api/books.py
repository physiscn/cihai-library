"""
书籍管理 API
"""
from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
import uuid
import os
from pathlib import Path

from app.database import get_db, Book

router = APIRouter()

# ========== Pydantic 模型 ==========

class BookResponse(BaseModel):
    id: str
    title: str
    author: Optional[str] = None
    publisher: Optional[str] = None
    cover: Optional[str] = None
    word_count: int = 0
    description: Optional[str] = None
    created_at: str

    class Config:
        from_attributes = True


class BookListResponse(BaseModel):
    total: int
    books: List[BookResponse]


# ========== API 端点 ==========

@router.get("", response_model=BookListResponse)
async def list_books(
    skip: int = 0,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """获取书籍列表"""
    total = db.query(Book).count()
    books = db.query(Book).order_by(Book.created_at.desc()).offset(skip).limit(limit).all()
    
    return BookListResponse(
        total=total,
        books=[BookResponse(
            id=b.id,
            title=b.title,
            author=b.author,
            publisher=b.publisher,
            cover=b.cover,
            word_count=b.word_count,
            description=b.description,
            created_at=b.created_at.isoformat()
        ) for b in books]
    )


@router.get("/{book_id}", response_model=BookResponse)
async def get_book(book_id: str, db: Session = Depends(get_db)):
    """获取单本书籍详情"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="书籍不存在")
    
    return BookResponse(
        id=book.id,
        title=book.title,
        author=book.author,
        publisher=book.publisher,
        cover=book.cover,
        word_count=book.word_count,
        description=book.description,
        created_at=book.created_at.isoformat()
    )


@router.get("/{book_id}/file")
async def get_book_file(book_id: str, db: Session = Depends(get_db)):
    """获取书籍文件（供阅读器使用）"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="书籍不存在")
    
    if not os.path.exists(book.file_path):
        raise HTTPException(status_code=404, detail="文件不存在")
    
    return FileResponse(
        path=book.file_path,
        media_type="application/epub+zip",
        filename=f"{book.title}.epub"
    )


@router.post("/import")
async def import_books_from_folder(db: Session = Depends(get_db)):
    """从 books 文件夹导入所有 epub 文件"""
    from app.services.epub_parser import EPUBParser
    
    # 使用项目根目录的 books 文件夹
    project_root = Path(__file__).resolve().parents[3]  # .../cihai-library
    books_dir = project_root / "books"
    
    if not books_dir.exists():
        raise HTTPException(status_code=400, detail="books 文件夹不存在")
    
    imported = []
    parser = EPUBParser()
    
    for filename in os.listdir(str(books_dir)):
        if filename.endswith('.epub'):
            file_path = str(books_dir / filename)
            
            # 检查是否已导入
            existing = db.query(Book).filter(Book.file_path == file_path).first()
            if existing:
                continue
            
            try:
                # 解析 epub
                metadata = parser.parse(file_path)
                
                # 创建书籍记录
                book = Book(
                    id=str(uuid.uuid4()),
                    title=metadata.get('title', filename),
                    author=metadata.get('author', '未知'),
                    publisher=metadata.get('publisher', ''),
                    cover=metadata.get('cover', ''),
                    file_path=file_path,
                    word_count=metadata.get('word_count', 0),
                    description=metadata.get('description', '')
                )
                
                db.add(book)
                imported.append(book.title)
            except Exception as e:
                print(f"导入 {filename} 失败: {e}")
    
    db.commit()
    
    return {"imported": len(imported), "books": imported}


@router.delete("/{book_id}")
async def delete_book(book_id: str, db: Session = Depends(get_db)):
    """删除书籍"""
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="书籍不存在")
    
    db.delete(book)
    db.commit()
    
    return {"message": "删除成功"}
