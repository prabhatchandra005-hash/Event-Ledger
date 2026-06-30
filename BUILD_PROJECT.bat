@echo off
REM Master build script for Event Ledger Project
REM This script creates all directories and files

setlocal enabledelayedexpansion

cd /d C:\Users\prabh\IdeaProjects\Test

echo ======================================================
echo Event Ledger Project - Complete Build Script
echo ======================================================
echo.

REM Step 1: Create all directories
echo [1/3] Creating directory structure...

mkdir gateway\src\main\java\com\eventledger\gateway\domain 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\service 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\controller 2>nul
mkdir gateway\src\main\resources 2>nul
mkdir gateway\src\test\java\com\eventledger\gateway 2>nul

mkdir account-service\src\main\java\com\eventledger\account\domain 2>nul
mkdir account-service\src\main\java\com\eventledger\account\service 2>nul
mkdir account-service\src\main\java\com\eventledger\account\controller 2>nul
mkdir account-service\src\main\resources 2>nul
mkdir account-service\src\test\java\com\eventledger\account 2>nul

echo [OK] Directory structure created

REM Step 2: Run Python generator
echo.
echo [2/3] Generating Java source files...
echo Please ensure Python 3 is installed on your system.
echo.

REM Check if Python is available
where python >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Found Python, running generator...
    python setup_project.py
    if %ERRORLEVEL% EQU 0 (
        echo [OK] Java files generated successfully
    ) else (
        echo [ERROR] Python generator failed
    )
) else (
    echo [WARNING] Python not found in PATH
    echo Install Python from https://www.python.org/downloads/
    echo Then run: python setup_project.py
)

REM Step 3: Open IntelliJ to refresh
echo.
echo [3/3] Project setup complete!
echo.
echo ======================================================
echo Next Steps:
echo ======================================================
echo 1. Refresh IntelliJ: File ^> Sync with File System
echo 2. Reload Maven: Right-click pom.xml ^> Maven ^> Reload
echo 3. Build: mvn clean install
echo 4. Run services: docker-compose up --build
echo ======================================================
echo.
pause
