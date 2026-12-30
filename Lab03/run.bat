@echo off
setlocal
cd /d "%~dp0"
chcp 65001 >nul
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
echo === LAB 03 - LOGICAL CLOCK SIMULATOR ===

set "PY=python"
python -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1
if not errorlevel 1 goto ready
set "PY=py -3"
py -3 -c "import sys; sys.exit(sys.version_info < (3, 9))" >nul 2>&1
if not errorlevel 1 goto ready
echo Can cai Python 3.9 tro len va them Python vao PATH.
pause
exit /b 1

:ready
%PY% -u "code\simulator.py"
set "RESULT=%errorlevel%"
echo.
if not "%RESULT%"=="0" echo Lab 03 gap loi. Xem thong bao o tren.
pause
exit /b %RESULT%
