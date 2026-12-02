@echo off
chcp 65001 >nul

set "ROOT_DIR=%~dp0"
cd /d "%ROOT_DIR%"

set "PYTHON_CMD=python"
if exist "%ROOT_DIR%.venv\Scripts\python.exe" (
    set "PYTHON_CMD=%ROOT_DIR%.venv\Scripts\python.exe"
)

echo [1/2] Running Python analyzer...
"%PYTHON_CMD%" -u -m src.main
if errorlevel 1 goto :error

echo [2/2] Converting tech_tree.dot to SVG...
if not exist "%ROOT_DIR%web\public" mkdir "%ROOT_DIR%web\public"
dot -Tsvg "%ROOT_DIR%tmp\tech_tree.dot" > "%ROOT_DIR%web\public\tech_tree.svg"
if errorlevel 1 (
    echo [WARN] dot returned non-zero exit code. Continuing with generated SVG...
)

for %%A in ("%ROOT_DIR%web\public\tech_tree.svg") do (
    if %%~zA==0 (
        echo [ERROR] tech_tree.svg is empty.
        goto :error
    )
)

echo.
echo Analyze succeeded!
if /i not "%~1"=="--nopause" pause
exit /b 0

:error
echo.
echo Analyze failed!
if /i not "%~1"=="--nopause" pause
exit /b 1