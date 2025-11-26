@echo off
REM Navigator Auto-Update Launcher
REM ================================

echo.
echo ========================================
echo   NAVIGATOR - AUTO-UPDATING MAP
echo ========================================
echo.

echo [1] Opening auto-refresh map...
echo [2] Run navigator command in another terminal
echo.
echo Instructions:
echo   1. Browser will open showing the live map
echo   2. Open PowerShell (or use another terminal)
echo   3. Run: python main.py --mode live --no-prompt --source Pune --destination Mumbai
echo   4. Watch map update automatically!
echo.

start "" auto_refresh_map.html

echo [OK] Browser opened. Now run navigator commands in PowerShell.
echo.
pause
