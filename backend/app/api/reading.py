"""
阅读进度 API
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import uuid

from app.database import get_db, ReadingProgress, Bookmark, Note

router = APIRouter()

# ========== Pydantic 模型 ==========

class ProgressUpdate(BaseModel):
    book_id: str
    cfi: str
    chapter: Optional[str] = None
    chapter_index: Optional[int] = 0
    percentage: Optional[float] = 0.0


class ProgressResponse(BaseModel):
    id: str
    book_id: str
    cfi: str
    chapter: Optional[str]
    chapter_index: int
    percentage: float
    last_read_at: str


class BookmarkCreate(BaseModel):
    book_id: str
    cfi: str
    chapter: Optional[str] = None
    text: Optional[str] = None


class BookmarkResponse(BaseModel):
    id: str
    book_id: str
    cfi: str
    chapter: Optional[str]
    text: Optional[str]
    created_at: str


class NoteCreate(BaseModel):
    book_id: str
    cfi: str
    highlighted_text: Optional[str] = None
    note: str
    color: Optional[str] = "yellow"


class NoteResponse(BaseModel):
    id: str
    book_id: str
    cfi: str
    highlighted_text: Optional[str]
    note: str
    color: str
    created_at: str


# ========== 阅读进度 API ==========

@router.get("/progress/{book_id}", response_model=ProgressResponse)
async def get_progress(book_id: str, db: Session = Depends(get_db)):
    """获取指定书籍的阅读进度"""
    progress = db.query(ReadingProgress).filter(
        ReadingProgress.book_id == book_id
    ).first()
    
    if not progress:
        raise HTTPException(status_code=404, detail="无阅读记录")
    
    return ProgressResponse(
        id=progress.id,
        book_id=progress.book_id,
        cfi=progress.cfi,
        chapter=progress.chapter,
        chapter_index=progress.chapter_index,
        percentage=progress.percentage,
        last_read_at=progress.last_read_at.isoformat()
    )


@router.post("/progress", response_model=ProgressResponse)
async def update_progress(data: ProgressUpdate, db: Session = Depends(get_db)):
    """更新阅读进度"""
    progress = db.query(ReadingProgress).filter(
        ReadingProgress.book_id == data.book_id
    ).first()
    
    if progress:
        # 更新现有进度
        progress.cfi = data.cfi
        progress.chapter = data.chapter
        progress.chapter_index = data.chapter_index
        progress.percentage = data.percentage
        progress.last_read_at = datetime.utcnow()
    else:
        # 创建新进度
        progress = ReadingProgress(
            id=str(uuid.uuid4()),
            book_id=data.book_id,
            cfi=data.cfi,
            chapter=data.chapter,
            chapter_index=data.chapter_index,
            percentage=data.percentage
        )
        db.add(progress)
    
    db.commit()
    db.refresh(progress)
    
    return ProgressResponse(
        id=progress.id,
        book_id=progress.book_id,
        cfi=progress.cfi,
        chapter=progress.chapter,
        chapter_index=progress.chapter_index,
        percentage=progress.percentage,
        last_read_at=progress.last_read_at.isoformat()
    )


# ========== 书签 API ==========

@router.get("/bookmarks/{book_id}")
async def get_bookmarks(book_id: str, db: Session = Depends(get_db)):
    """获取指定书籍的书签列表"""
    bookmarks = db.query(Bookmark).filter(
        Bookmark.book_id == book_id
    ).order_by(Bookmark.created_at.desc()).all()
    
    return [
        BookmarkResponse(
            id=b.id,
            book_id=b.book_id,
            cfi=b.cfi,
            chapter=b.chapter,
            text=b.text,
            created_at=b.created_at.isoformat()
        ) for b in bookmarks
    ]


@router.post("/bookmarks", response_model=BookmarkResponse)
async def create_bookmark(data: BookmarkCreate, db: Session = Depends(get_db)):
    """创建书签"""
    bookmark = Bookmark(
        id=str(uuid.uuid4()),
        book_id=data.book_id,
        cfi=data.cfi,
        chapter=data.chapter,
        text=data.text
    )
    
    db.add(bookmark)
    db.commit()
    db.refresh(bookmark)
    
    return BookmarkResponse(
        id=bookmark.id,
        book_id=bookmark.book_id,
        cfi=bookmark.cfi,
        chapter=bookmark.chapter,
        text=bookmark.text,
        created_at=bookmark.created_at.isoformat()
    )


@router.delete("/bookmarks/{bookmark_id}")
async def delete_bookmark(bookmark_id: str, db: Session = Depends(get_db)):
    """删除书签"""
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()
    if not bookmark:
        raise HTTPException(status_code=404, detail="书签不存在")
    
    db.delete(bookmark)
    db.commit()
    
    return {"message": "删除成功"}


# ========== 笔记 API ==========

@router.get("/notes/{book_id}")
async def get_notes(book_id: str, db: Session = Depends(get_db)):
    """获取指定书籍的笔记列表"""
    notes = db.query(Note).filter(
        Note.book_id == book_id
    ).order_by(Note.created_at.desc()).all()
    
    return [
        NoteResponse(
            id=n.id,
            book_id=n.book_id,
            cfi=n.cfi,
            highlighted_text=n.highlighted_text,
            note=n.note,
            color=n.color,
            created_at=n.created_at.isoformat()
        ) for n in notes
    ]


@router.post("/notes", response_model=NoteResponse)
async def create_note(data: NoteCreate, db: Session = Depends(get_db)):
    """创建笔记"""
    note = Note(
        id=str(uuid.uuid4()),
        book_id=data.book_id,
        cfi=data.cfi,
        highlighted_text=data.highlighted_text,
        note=data.note,
        color=data.color
    )
    
    db.add(note)
    db.commit()
    db.refresh(note)
    
    return NoteResponse(
        id=note.id,
        book_id=note.book_id,
        cfi=note.cfi,
        highlighted_text=note.highlighted_text,
        note=note.note,
        color=note.color,
        created_at=note.created_at.isoformat()
    )


@router.delete("/notes/{note_id}")
async def delete_note(note_id: str, db: Session = Depends(get_db)):
    """删除笔记"""
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="笔记不存在")
    
    db.delete(note)
    db.commit()
    
    return {"message": "删除成功"}
