@echo off
SET "PATH=C:\ffmpeg\ffmpeg-2026-06-08-git-6028720d70-essentials_build\bin;%PATH%"
echo ===================================================
echo     Voice-to-Text Application Setup and Start      
echo ===================================================
echo.

:: Check for python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.11+ and try again.
    pause
    exit /b 1
)

:: Create Virtual Environment
IF NOT EXIST "venv" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

:: Activate Virtual Environment
call venv\Scripts\activate.bat

:: Install Requirements
echo [INFO] Installing/Upgrading dependencies...
pip install -q --upgrade pip
pip install -r requirements.txt

:: Start Application
echo [INFO] Starting FastAPI server on http://localhost:8001
echo [INFO] Press Ctrl+C to stop the server.
echo.
python -m uvicorn app.main:app --host 127.0.0.1 --port 8001 --reload
