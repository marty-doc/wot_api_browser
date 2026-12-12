@echo off
setlocal
title WoT API Browser

rem The project may be installed on any drive. Resolve all paths from this BAT.
cd /d "%~dp0"
set "PROJECT_DIR=%~dp0"
set "CONFIG_DIR=%PROJECT_DIR%wotdata\_system\config"
set "PYTHON_PATH_FILE=%CONFIG_DIR%\python27_path.txt"
set "PYTHON_EXE="

echo ==========================================
echo       WoT API Browser - Python 2.7
echo ==========================================
echo.

rem Use the interpreter selected and saved in the application GUI.
if exist "%PYTHON_PATH_FILE%" set /p PYTHON_EXE=<"%PYTHON_PATH_FILE%"
if defined PYTHON_EXE if not exist "%PYTHON_EXE%" set "PYTHON_EXE="

rem Backward-compatible default for the current installation.
if not defined PYTHON_EXE if exist "C:\Python27\python.exe" set "PYTHON_EXE=C:\Python27\python.exe"

rem On first launch, open a file picker so Python can be installed anywhere.
if not defined PYTHON_EXE (
    echo No saved Python 2.7 interpreter was found. Select python.exe...
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%PROJECT_DIR%include\select_python27.ps1"
    if errorlevel 1 (
        echo.
        echo Python 2.7 was not configured. Application was not started.
        pause
        exit /b 1
    )
    if exist "%PYTHON_PATH_FILE%" set /p PYTHON_EXE=<"%PYTHON_PATH_FILE%"
)

if not defined PYTHON_EXE (
    echo ERROR: Python interpreter path is empty.
    pause
    exit /b 1
)

if not exist "%PYTHON_EXE%" (
    echo ERROR: Saved Python interpreter was not found:
    echo %PYTHON_EXE%
    echo Use the Choose Python 2.7 control in the GUI after restoring the interpreter.
    pause
    exit /b 1
)

if not exist "%PROJECT_DIR%wot_api_browser.py" (
    echo ERROR: wot_api_browser.py was not found:
    echo %PROJECT_DIR%wot_api_browser.py
    pause
    exit /b 1
)

echo Selected Python:
"%PYTHON_EXE%" -c "import sys; print(sys.executable); print(sys.version); sys.exit(0 if sys.version_info[:2] == (2, 7) else 2)"
if errorlevel 1 (
    echo ERROR: The configured interpreter is not Python 2.7.
    echo Select the correct python.exe using the first-run picker or GUI.
    pause
    exit /b 1
)

echo.
echo Starting WoT API Browser...
echo.
"%PYTHON_EXE%" "%PROJECT_DIR%wot_api_browser.py"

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
