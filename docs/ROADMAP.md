# 辞海文库 - 项目规划

> 一期目标：epub 电子书阅读 + 跨书全文搜索

## 项目愿景

打造一个类似「得到电子书」「微信读书」的个人电子书库，支持：
- 沉浸式阅读体验
- 跨书籍全文检索
- 个人知识管理（书签、笔记、高亮）

## 技术栈

### 前端（移动端优先）
- **框架**: React 18 + TypeScript + Vite
- **阅读引擎**: epub.js + react-reader
- **样式**: TailwindCSS
- **状态管理**: Zustand（轻量级）
- **PWA**: 支持安装到手机桌面

### 后端
- **框架**: Python FastAPI
- **epub 解析**: ebooklib
- **API 文档**: 自动生成 OpenAPI

### 搜索引擎
- **一期**: SQLite FTS5（轻量级，零配置）
- **二期**: MeiliSearch（更强大的全文搜索）

### 存储
- **一期**: SQLite + 文件系统（本地测试）
- **二期**: PostgreSQL + 云存储

## 一期功能范围

### P0 - 核心功能
- [ ] 书库管理
  - [ ] 预置书库导入
  - [ ] 书籍列表展示（封面、书名、作者）
  - [ ] 书籍元数据解析（从 epub 提取）
  
- [ ] 阅读器基础
  - [ ] epub 渲染
  - [ ] 翻页（滑动/点击）
  - [ ] 字号调整
  - [ ] 背景色切换（白/黄/黑）
  - [ ] 阅读进度保存
  
- [ ] 全文搜索
  - [ ] epub 内容解析与索引
  - [ ] 跨书全文检索
  - [ ] 搜索结果展示
  - [ ] 点击跳转到原文位置

### P1 - 进阶功能
- [ ] 书签管理
- [ ] 笔记功能
- [ ] 高亮标注
- [ ] 阅读统计

### P2 - 二期规划
- [ ] 用户系统
- [ ] 用户上传书籍
- [ ] 云端同步
- [ ] AI 辅助阅读（摘要、问答）

## 数据模型

### 书籍 (Book)
```python
{
    "id": "uuid",
    "title": "书名",
    "author": "作者",
    "publisher": "出版社",
    "cover": "封面图片路径",
    "file_path": "epub 文件路径",
    "word_count": 字数,
    "created_at": "导入时间",
    "updated_at": "更新时间"
}
```

### 阅读进度 (ReadingProgress)
```python
{
    "id": "uuid",
    "book_id": "书籍 ID",
    "cfi": "epub CFI 位置",
    "chapter": "章节名",
    "percentage": "阅读百分比",
    "last_read_at": "最后阅读时间"
}
```

### 书签 (Bookmark)
```python
{
    "id": "uuid",
    "book_id": "书籍 ID",
    "cfi": "epub CFI 位置",
    "chapter": "章节名",
    "text": "书签文本",
    "created_at": "创建时间"
}
```

### 笔记 (Note)
```python
{
    "id": "uuid",
    "book_id": "书籍 ID",
    "cfi": "epub CFI 位置",
    "highlighted_text": "高亮文本",
    "note": "笔记内容",
    "color": "高亮颜色",
    "created_at": "创建时间"
}
```

## 项目里程碑

### Milestone 1: 基础框架（预计 1-2 天）
- 项目初始化（前端 + 后端）
- 基础 API 搭建
- 前端路由和页面框架

### Milestone 2: 书库管理（预计 2-3 天）
- epub 解析
- 书籍元数据提取
- 书籍列表 API 和 UI

### Milestone 3: 阅读器基础（预计 3-4 天）
- epub.js 集成
- 阅读器 UI
- 进度保存

### Milestone 4: 全文搜索（预计 3-4 天）
- epub 内容提取
- 全文索引构建
- 搜索 API 和 UI

### Milestone 5: 进阶功能（预计 2-3 天）
- 书签
- 笔记
- 高亮

## 开发环境

### 前端
```bash
cd frontend
npm install
npm run dev
```

### 后端
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## 参考资料

- [epub.js 官方文档](https://github.com/futurepress/epub.js)
- [react-reader](https://github.com/gerhardsletten/react-reader)
- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [ebooklib 文档](https://github.com/aerkalov/ebooklib)
