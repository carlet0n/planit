@echo off
echo Starting Garden Planner Application...
echo.

echo Installing Python dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install Python dependencies
    pause
    exit /b 1
)

echo.
echo Installing frontend dependencies...
cd frontend
npm install
if %errorlevel% neq 0 (
    echo Failed to install frontend dependencies
    pause
    exit /b 1
)

echo.
echo Starting backend server on port 8000...
cd ..
start "Backend Server" python start_backend.py

echo Waiting for backend to start...
timeout /t 3 /nobreak > nul

echo.
echo Starting frontend development server on port 3000...
cd frontend
start "Frontend Server" npm run dev

echo.
echo Both servers are starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Press any key to close this window (servers will continue running)
pause > nul