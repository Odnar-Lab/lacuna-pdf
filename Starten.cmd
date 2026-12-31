@echo off
cd /d "%~dp0"
call "%~dp0_python.cmd"
if errorlevel 1 exit /b 1
if defined PYW (start "" %PYW% -B "%~dp0start.py" & exit /b)
%PY% -B "%~dp0start.py"
