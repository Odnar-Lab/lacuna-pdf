@echo off
cd /d "%~dp0"
where pythonw >nul 2>nul || (
  echo Python 3 fehlt. Bitte von https://www.python.org/downloads/ installieren.
  pause
  exit /b 1
)
start "" pythonw -B start.py
