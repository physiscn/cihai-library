"""
全文搜索 API
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional

from app.database import get_db
from app.services.search_indexer import SearchIndexer

router = APIRouter()

# ========== Pydantic 模型 ==========

class SearchResult(BaseModel):
    book_id: str
    book_title: str
    chapter: str
    highlight: str  # 匹配的关键词上下文


class SearchResponse(BaseModel):
    query: str
    total: int
    results: List[SearchResult]


# ========== API 端点 ==========

@router.get("", response_model=SearchResponse)
async def search(
    q: str,
    limit: int = 20,
    db: Session = Depends(get_db)
):
    """
    全文搜索
    
    - **q**: 搜索关键词
    - **limit**: 返回结果数量限制
    """
    indexer = SearchIndexer()
    results = indexer.search(q, limit)
    
    return SearchResponse(
        query=q,
        total=len(results),
        results=[SearchResult(**r) for r in results]
    )


@router.post("/index")
async def build_index(db: Session = Depends(get_db)):
    """
    构建全文索引
    
    解析所有 epub 文件并建立搜索索引
    """
    indexer = SearchIndexer()
    result = indexer.build_index()
    
    return result
