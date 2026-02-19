@echo off
echo ===================================================
echo   Visual Product Matcher - Startup Script
echo ===================================================

echo [1/2] Starting Backend Server (FastAPI)...
start "Backend API" cmd /k "cd backend && python -m uvicorn main:app --reload --port 8000"

echo [2/2] Starting Frontend Server (React)...
start "Frontend UI" cmd /k "cd frontend && npm run dev"

echo.
echo ===================================================
echo   Application is starting!
echo ===================================================
echo   Backend API: http://localhost:8000
echo   Frontend UI: http://localhost:5173 (Check popup window for exact URL)
echo.
echo   You can close this window, but keep the other two command windows open.
pause
