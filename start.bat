@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo.
echo ========================================
echo   Momo agent - starting
echo ========================================
echo.
echo Wait for browser to open (5-10 sec)
echo Close this window will close the UI
echo.
"C:\Users\Albert\Archive\Projects\threads-crawler\.venv\Scripts\python.exe" -m streamlit run app.py --server.headless=false --browser.serverAddress=localhost --server.port=8511
pause
