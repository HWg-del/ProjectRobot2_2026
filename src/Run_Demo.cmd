@echo off
setlocal
cd /d "%~dp0"
set "PY=python"
if exist "..\.venv\Scripts\python.exe" set "PY=..\.venv\Scripts\python.exe"
"%PY%" -B face_protection.py %*
if errorlevel 1 (
    echo Install the packages listed in src\requirements.txt and check Python Tk support.
    pause
    exit /b 1
)
