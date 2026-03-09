@echo off
echo ========================================
echo 辞海文库 - 启动脚本
echo ========================================

echo.
echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo 错误：未找到 Python，请先安装 Python 3.10+
    pause
    exit /b 1
)

echo.
echo [2/3] 安装后端依赖...
cd backend
pip install -r requirements.txt -q

echo.
echo [3/3] 启动后端服务...
echo 后端地址: http://localhost:8000
echo API 文档: http://localhost:8000/docs
echo.
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
