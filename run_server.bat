@echo off
title NEWTECH AUTOCOMPONENTS - Django Web Server
color 0B
echo =========================================================================
echo   NEWTECH AUTOCOMPONENTS PVT LTD - Web Platform Server
echo   IATF 16949:2016 Certified Machined Components Manufacturer
echo =========================================================================
echo.

cd /d "%~dp0"

echo [1/3] Checking Python virtual environment...
if not exist "venv\Scripts\python.exe" (
    echo [ERROR] Virtual environment not found at %~dp0venv!
    pause
    exit /b 1
)

echo [2/3] Verifying database and migrations...
"venv\Scripts\python.exe" manage.py migrate --noinput
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Database migration encountered an issue. Proceeding with caution...
)

echo.
echo [3/3] Starting Django Web Server on http://127.0.0.1:8000 ...
echo.
echo   * Public Website:   http://127.0.0.1:8000/
echo   * Custom CMS Portal: http://127.0.0.1:8000/cms/
echo   * Django Admin:     http://127.0.0.1:8000/admin/
echo.
echo Press Ctrl+C in this terminal window to stop the server at any time.
echo =========================================================================
echo.

start "" "http://127.0.0.1:8000/"
"venv\Scripts\python.exe" manage.py runserver 0.0.0.0:8000

pause
