@echo off
setlocal
pushd "%~dp0" || exit /b 1

set "LIBRARY_DEMO=1"
set "PYTHONUTF8=1"
set "PYTHONUNBUFFERED=1"
set "DEMO_PYTHON=.venv\Scripts\python.exe"

if not exist "%DEMO_PYTHON%" (
    python -m venv .venv
    if errorlevel 1 goto failed
)

"%DEMO_PYTHON%" -c "import django, tzdata, waitress" >nul 2>&1
if errorlevel 1 (
    "%DEMO_PYTHON%" -m pip install -r requirements.txt
    if errorlevel 1 goto failed
)

"%DEMO_PYTHON%" manage.py migrate --noinput
if errorlevel 1 goto failed
"%DEMO_PYTHON%" manage.py seed_demo
if errorlevel 1 goto failed

if /i "%~1"=="--prepare" goto success
"%DEMO_PYTHON%" manage.py serve_demo %*
if errorlevel 1 goto failed

:success
popd
exit /b 0

:failed
popd
exit /b 1
