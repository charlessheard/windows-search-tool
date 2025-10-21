@echo off
REM Automated EXE Builder for File Search Tool
REM This script installs PyInstaller and builds the executable

title Building File Search Tool EXE

echo ========================================
echo   File Search Tool - EXE Builder
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [1/4] Checking for PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo PyInstaller not found. Installing...
    pip install pyinstaller
    if errorlevel 1 (
        echo.
        echo ERROR: Failed to install PyInstaller
        pause
        exit /b 1
    )
) else (
    echo PyInstaller is already installed.
)

echo.
echo [2/4] Cleaning previous builds...
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "*.spec" del /q "*.spec"

echo.
echo [3/4] Building executable...
echo This may take a minute or two...
echo.

REM Changed --name to "FileSearchTool" (without .py)
pyinstaller --onefile ^
    --console ^
    --name "FileSearchTool" ^
    --icon=NONE ^
    --clean ^
    filesearchtool.py

if errorlevel 1 (
    echo.
    echo ERROR: Build failed!
    pause
    exit /b 1
)

echo.
echo [4/4] Cleaning up temporary files...
rmdir /s /q "build"
del /q "*.spec"

echo.
echo ========================================
echo   BUILD COMPLETE!
echo ========================================
echo.
echo Your executable is ready:
echo   Location: dist\FileSearchTool.exe
echo.
echo You can now:
echo   1. Copy FileSearchTool.exe to any folder
echo   2. Run it on any Windows PC (no Python needed)
echo   3. Delete the build files if you want
echo.

REM Try to open the dist folder
if exist "dist" (
    echo Opening dist folder...
    explorer "dist"
)

echo.
pause