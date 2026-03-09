"""
数据库配置与模型
"""
from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

# 数据库路径
DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "cihai.db")
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# SQLite 数据库
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # SQLite 需要这个配置
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """获取数据库会话"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """创建所有表"""
    Base.metadata.create_all(bind=engine)


# ========== 数据模型 ==========

class Book(Base):
    """书籍表"""
    __tablename__ = "books"

    id = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    author = Column(String, index=True)
    publisher = Column(String)
    cover = Column(String)  # 封面图片路径
    file_path = Column(String, nullable=False)  # epub 文件路径
    word_count = Column(Integer, default=0)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ReadingProgress(Base):
    """阅读进度表"""
    __tablename__ = "reading_progress"

    id = Column(String, primary_key=True)
    book_id = Column(String, nullable=False, index=True)
    cfi = Column(String)  # epub CFI 位置
    chapter = Column(String)  # 章节名
    chapter_index = Column(Integer, default=0)
    percentage = Column(Float, default=0.0)  # 阅读百分比
    last_read_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Bookmark(Base):
    """书签表"""
    __tablename__ = "bookmarks"

    id = Column(String, primary_key=True)
    book_id = Column(String, nullable=False, index=True)
    cfi = Column(String, nullable=False)
    chapter = Column(String)
    text = Column(Text)  # 书签文本
    created_at = Column(DateTime, default=datetime.utcnow)


class Note(Base):
    """笔记表"""
    __tablename__ = "notes"

    id = Column(String, primary_key=True)
    book_id = Column(String, nullable=False, index=True)
    cfi = Column(String, nullable=False)
    highlighted_text = Column(Text)
    note = Column(Text)  # 笔记内容
    color = Column(String, default="yellow")  # 高亮颜色
    created_at = Column(DateTime, default=datetime.utcnow)
