@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\python.exe" (
    echo Run setup_windows.bat first.
    pause
    exit /b 1
)
call "%~dp0_env.bat"
".venv\python.exe" main.py --mode demo --headless %*
set "CODE=%errorlevel%"
echo.
echo Exit code: %CODE%
pause
exit /b %CODE%
