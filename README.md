# 辞海文库

电子书阅读与全文搜索系统

## 快速开始

### 1. 后端

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --reload --port 8000
```

### 2. 前端

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

### 3. 导入书籍

1. 将 epub 文件放入 `books/` 目录
2. 访问前端页面，点击"导入书籍"按钮

### 4. 构建全文索引

```bash
# 访问以下 URL 构建搜索索引
POST http://localhost:8000/api/search/index
```

## 功能特性

### 一期功能

- ✅ EPUB 电子书阅读
- ✅ 阅读进度保存
- ✅ 字号、主题调整
- ✅ 跨书全文搜索
- ✅ 书签管理
- ✅ 笔记功能

### 二期规划

- [ ] 用户系统
- [ ] 用户上传书籍
- [ ] 云端同步
- [ ] AI 辅助阅读

## 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | React 18 + TypeScript + Vite |
| 阅读引擎 | epub.js + react-reader |
| 后端 | Python FastAPI |
| 数据库 | SQLite (一期) / PostgreSQL (二期) |
| 搜索引擎 | SQLite FTS5 (一期) / MeiliSearch (二期) |

## 目录结构

```
cihai-library/
├── frontend/           # React 前端
│   ├── src/
│   │   ├── pages/      # 页面组件
│   │   ├── App.tsx     # 主应用
│   │   └── ...
│   └── package.json
├── backend/            # FastAPI 后端
│   ├── app/
│   │   ├── api/        # API 路由
│   │   ├── services/   # 业务服务
│   │   ├── database.py # 数据模型
│   │   └── main.py     # 应用入口
│   └── requirements.txt
├── books/              # 书库目录
├── docs/               # 项目文档
└── README.md
```

## API 文档

启动后端后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
