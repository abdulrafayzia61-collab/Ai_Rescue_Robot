@echo off
setlocal
cd /d "%~dp0"
echo === Rescue Robot setup (64-bit Windows 10/11, internet needed once) ===
if /i not "%PROCESSOR_ARCHITECTURE%"=="AMD64" if /i not "%PROCESSOR_ARCHITEW6432%"=="AMD64" echo WARNING: this setup is meant for x64 Windows.
if exist ".venv\python.exe" goto check

if not exist "tools" mkdir "tools"
if not exist "tools\micromamba.exe" (
    echo Downloading micromamba, a small installer for conda-forge packages...
    curl -L --fail -o "tools\micromamba.exe" https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-win-64.exe
    if errorlevel 1 (
        if exist "tools\micromamba.exe" del "tools\micromamba.exe"
        echo ERROR: download failed. Check your internet connection and run this file again.
        goto fail
    )
)
echo Creating .venv with Python 3.11 and PyBullet, this can take several minutes...
"tools\micromamba.exe" --root-prefix "%~dp0.mamba" create -y -p "%~dp0.venv" --override-channels -c conda-forge python=3.11 "libblas=*=*openblas" --file requirements.txt
if errorlevel 1 (
    echo ERROR: package installation failed. Read the messages above, delete the .venv folder and retry.
    goto fail
)

:check
call "%~dp0_env.bat"
".venv\python.exe" -c "import sys; assert sys.version_info[:2]==(3,11), 'need Python 3.11'; import pybullet, numpy, pytest, tkinter; print('Imports OK, Python', sys.version.split()[0])"
if errorlevel 1 (
    echo ERROR: the environment is broken. Delete the .venv folder and run setup again.
    goto fail
)
echo.
echo Setup complete. Now run run_demo.bat
pause
exit /b 0

:fail
pause
exit /b 1
