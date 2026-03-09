@echo off
echo ========================================
echo 辞海文库 - 启动脚本
echo ========================================

echo.
echo [1/2] 启动后端服务...
cd backend
start "辞海文库-后端" cmd /k "venv\Scripts\activate && uvicorn app.main:app --reload --port 8000"
cd ..

echo [2/2] 启动前端服务...
cd frontend
start "辞海文库-前端" cmd /k "npm run dev"
cd ..

echo.
echo ========================================
echo 启动完成！
echo 前端: http://localhost:5173
echo 后端: http://localhost:8000
echo API文档: http://localhost:8000/docs
echo ========================================
pause
