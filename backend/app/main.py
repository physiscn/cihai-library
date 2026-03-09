"""
万卷 - 辞海文库 FastAPI 后端
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import os
from pathlib import Path

from app.api import books, reading, search
from app.database import create_tables


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时创建数据库表
    create_tables()
    yield


app = FastAPI(
    title="万卷 API",
    description="电子书阅读与全文搜索系统",
    version="0.1.0",
    lifespan=lifespan
)

# CORS 配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 前端路径 - 绝对路径
frontend_path = Path("C:/Users/tlj/.easyclaw/workspace/cihai-library/frontend")


# 首页
@app.get("/")
async def root():
    """首页"""
    index_path = frontend_path / "index.html"
    if not index_path.exists():
        return {"error": "index.html not found", "path": str(index_path)}
    return FileResponse(path=str(index_path))

# 其他页面路由
@app.get("/{page}")
async def serve_pages(page: str):
    """处理 reader.html, search.html 等页面"""
    allowed_pages = ['reader.html', 'search.html', 'login.html', 'profile.html', 'register.html', 'admin.html']
    if page in allowed_pages:
        page_path = frontend_path / page
        if page_path.exists():
            return FileResponse(path=str(page_path))
    # 如果是 /reader.html?id=xxx 格式，重定向到正确的路由
    if page.startswith('reader.html'):
        page_path = frontend_path / 'reader.html'
        if page_path.exists():
            return FileResponse(path=str(page_path))
    return {"error": "Not Found"}, 404

# 处理带查询参数的页面路由
@app.get("/reader.html")
async def serve_reader():
    """处理 reader.html"""
    page_path = frontend_path / 'reader.html'
    if page_path.exists():
        return FileResponse(path=str(page_path))
    return {"error": "Not Found"}, 404

@app.get("/search.html")
async def serve_search():
    """处理 search.html"""
    page_path = frontend_path / 'search.html'
    if page_path.exists():
        return FileResponse(path=str(page_path))
    return {"error": "Not Found"}, 404


# 注册路由
app.include_router(books.router, prefix="/api/books", tags=["书籍管理"])
app.include_router(reading.router, prefix="/api/reading", tags=["阅读进度"])
app.include_router(search.router, prefix="/api/search", tags=["全文搜索"])


@app.get("/health")
async def health():
    """健康检查"""
    return {"status": "healthy"}
