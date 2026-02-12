@echo off
REM AI News Dashboard - Windows Task Scheduler Batch Script
REM This script runs the scrapers and can be scheduled to run daily

echo ================================================
echo AI News Dashboard - Automated Data Collection
echo ================================================
echo.

REM Change to project directory
cd /d "G:\T.A.S.K AI\Antigravity\Scraper"

REM Run the scrapers
echo Running scrapers...
python tools\run_all.py

REM Check if successful
if %ERRORLEVEL% EQU 0 (
    echo.
    echo ================================================
    echo SUCCESS! Data collection complete.
    echo ================================================
    echo.
    echo Dashboard data updated at: %date% %time%
    echo.
) else (
    echo.
    echo ================================================
    echo ERROR! Data collection failed.
    echo ================================================
    echo.
    echo Check error logs in .tmp\ directory
    echo.
)

REM Optional: Keep window open for debugging (remove for scheduled tasks)
REM pause
