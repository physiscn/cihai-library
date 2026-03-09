@echo off
echo ========================================
echo 辞海文库 - 环境初始化
echo ========================================

echo.
echo [1/3] 初始化后端...
cd backend
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
cd ..

echo.
echo [2/3] 初始化前端...
cd frontend
call npm install
cd ..

echo.
echo [3/3] 创建必要目录...
if not exist "books" mkdir books
if not exist "backend\data" mkdir backend\data
if not exist "backend\static\covers" mkdir backend\static\covers

echo.
echo ========================================
echo 初始化完成！
echo 运行 start.bat 启动服务
echo ========================================
pause
