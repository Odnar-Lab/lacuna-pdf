@echo off
rem Legt Verknuepfungen im Startmenue und auf dem Desktop an und startet Lacuna PDF.
rem Es wird sonst nichts am Rechner veraendert.
cd /d "%~dp0"
call "%~dp0_python.cmd"
if errorlevel 1 exit /b 1
%PY% -B "%~dp0verknuepfungen.py"
if errorlevel 1 (
  echo Die Verknuepfungen konnten nicht angelegt werden. / Could not create the shortcuts.
  pause
  exit /b 1
)
call "%~dp0Starten.cmd"
