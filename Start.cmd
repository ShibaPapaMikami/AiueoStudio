@echo off
setlocal
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
echo Run Setup.cmd first.
pause
exit /b 1
)
".venv\Scripts\python.exe" -X utf8 studio.py %*
if errorlevel 1 pause
