@echo off
rem Sucht Python 3.10 oder neuer und setzt PY (mit Konsole) und PYW (ohne Konsole, kann leer sein).
rem Der Platzhalter aus dem Microsoft Store zaehlt nicht: Er liefert beim Aufruf mit Argumenten nur einen Fehler.
set "PY="
set "PYW="
rem Das Windows-Paket bringt Python im Unterordner "python" mit. Dann wird nichts gesucht.
if not exist "%~dp0python\python.exe" goto :search
set PY="%~dp0python\python.exe"
set PYW="%~dp0python\pythonw.exe"
exit /b 0
:search
py -3 -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul && set "PY=py -3"
if defined PY (where pyw >nul 2>nul && set "PYW=pyw -3") & goto :found
python -c "import sys; sys.exit(sys.version_info < (3, 10))" >nul 2>nul && set "PY=python"
if defined PY (where pythonw >nul 2>nul && set "PYW=pythonw") & goto :found
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0_python-fehlt.ps1"
exit /b 1
:found
exit /b 0
