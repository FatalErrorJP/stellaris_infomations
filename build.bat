@echo off
chcp 65001 >nul

set "ROOT_DIR=%~dp0"
set "DOCS_DIR=%ROOT_DIR%docs"
set "GENERATED_DIR=%ROOT_DIR%web\src\generated"

echo [1/3] Cleaning docs and web\src\generated...
if exist "%DOCS_DIR%" rmdir /s /q "%DOCS_DIR%"
if exist "%GENERATED_DIR%" rmdir /s /q "%GENERATED_DIR%"

cd /d "%ROOT_DIR%web"

echo [2/3] Converting AsciiDoc files...
call npm run adoc
if errorlevel 1 goto :error

echo [3/3] Building with Eleventy...
call npx eleventy
if errorlevel 1 goto :error

echo.
echo Build succeeded!
if /i not "%~1"=="--nopause" pause
exit /b 0

:error
echo.
echo Build failed!
if /i not "%~1"=="--nopause" pause
exit /b 1