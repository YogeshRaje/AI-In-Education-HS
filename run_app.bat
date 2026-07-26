@echo off
REM ============================================================
REM  AI Teaching Assistant – SB4HSS FY26-27
REM  High School Teacher AI Agent (Streamlit App)
REM ============================================================
title AI Teaching Assistant – SB4HSS

echo.
echo  =======================================================
echo   IBM SkillsBuild – AI Teaching Assistant (SB4HSS)
echo   Launching Streamlit Web App...
echo  =======================================================
echo.

REM ── Change to the directory where this .bat file lives ──
cd /d "%~dp0"

REM ── Check Python ──
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not on PATH.
    echo         Download from https://python.org
    pause
    exit /b 1
)

REM ── Install / upgrade dependencies ──
echo  Installing required packages (first run may take a minute)...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    echo [ERROR] Package installation failed. Check internet connection.
    pause
    exit /b 1
)

echo.
echo  Starting the app at http://localhost:8501
echo  Press Ctrl+C in this window to stop the server.
echo.

REM ── Launch Streamlit ──
python -m streamlit run app.py --server.port 8501 --server.headless false

pause
