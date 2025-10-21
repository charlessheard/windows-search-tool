@echo off
REM Windows Batch File to Run File Search Tool
REM Simply double-click this file to run the program

title File Search Tool

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

REM Run the Python script
echo Starting File Search Tool...
echo.
python FileSearchTool.py

REM If the script exits with an error, pause so user can see the error
if errorlevel 1 (
    echo.
    echo An error occurred.
    pause
)

exit /b 0
