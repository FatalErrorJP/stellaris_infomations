@echo off
chcp 65001 >nul

set "ROOT_DIR=%~dp0"

call "%ROOT_DIR%analyze.bat" --nopause
if errorlevel 1 goto :error

call "%ROOT_DIR%build.bat" --nopause
if errorlevel 1 goto :error

echo.
echo All tasks succeeded!
if /i not "%~1"=="--nopause" pause
exit /b 0

:error
echo.
echo Process failed!
if /i not "%~1"=="--nopause" pause
exit /b 1