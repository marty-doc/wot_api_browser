@echo off
setlocal
title WoT API Browser

cd /d "%~dp0"

echo ==========================================
echo       WoT API Browser - Python 2.7
echo ==========================================
echo.

set "PYTHON_EXE=C:\Python27\python.exe"

if not exist "%PYTHON_EXE%" (
    echo ERROR: Python 2.7 not found:
    echo %PYTHON_EXE%
    echo.
    echo Edit PYTHON_EXE in this BAT file.
    pause
    exit /b 1
)

if not exist "wot_api_browser.py" (
    echo ERROR: wot_api_browser.pyc not found!
    echo Expected location:
    echo %CD%\wot_api_browser.py
    pause
    exit /b 1
)

echo Python:
"%PYTHON_EXE%" --version
echo.
echo Starting WoT API Browser...
echo.

"%PYTHON_EXE%" "wot_api_browser.py"

set "EXIT_CODE=%ERRORLEVEL%"

echo.
echo ==========================================
if "%EXIT_CODE%"=="0" (
    echo Application closed successfully.
) else (
    echo Application exited with error code: %EXIT_CODE%
)
echo ==========================================

pause
exit /b %EXIT_CODE%