@echo off
REM AI News Dashboard - Local Web Server
REM Serves the dashboard to avoid CORS issues

echo ================================================
echo AI News Dashboard - Local Web Server
echo ================================================
echo.

REM Change to project directory
cd /d "G:\T.A.S.K AI\Antigravity\Scraper"

echo Starting web server...
echo.
echo ================================================
echo Dashboard is now available at:
echo.
echo    http://localhost:8000/dashboard/index.html
echo.
echo ================================================
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start Python HTTP server
python -m http.server 8000
