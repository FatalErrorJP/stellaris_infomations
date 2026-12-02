@echo off
chcp 65001 >nul
cd /d "%~dp0web"

echo Starting Eleventy dev server...
echo Stop with Ctrl+C.
echo.
call npm run dev
if /i not "%~1"=="--nopause" pause