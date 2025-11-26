@echo off
REM Navigator Web Frontend Launcher

echo.
echo ========================================
echo   NAVIGATOR WEB INTERFACE
echo ========================================
echo.
echo Starting web server...
echo.
echo Open your browser to: http://localhost:5000
echo.
echo Press Ctrl+C to stop
echo.

cd /d "%~dp0"
python web_frontend.py

pause
