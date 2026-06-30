@echo off
REM Event Ledger Project Structure Generator Batch Script
REM Creates all directories and then runs the Python generator

echo ========================================
echo Event Ledger Project Generator
echo ========================================
echo.

cd /d C:\Users\prabh\IdeaProjects\Test

echo [1/3] Creating directory structure...
echo.

REM Gateway directories
mkdir gateway\src\main\java\com\eventledger\gateway 2>nul
mkdir gateway\src\main\resources 2>nul
mkdir gateway\src\test\java\com\eventledger\gateway 2>nul

REM Account-service directories
mkdir account-service\src\main\java\com\eventledger\account 2>nul
mkdir account-service\src\main\resources 2>nul
mkdir account-service\src\test\java\com\eventledger\account 2>nul

echo Directory structure created successfully!
echo.

echo [2/3] Running Python generator...
python generate_project.py

if errorlevel 1 (
    echo.
    echo Error: Python script execution failed.
    echo Please ensure Python is installed and available in PATH.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Project generation completed!
echo ========================================
echo.
echo Next steps:
echo 1. Review the generated files in:
echo    - gateway/
echo    - account-service/
echo 2. To build the project: mvn clean install
echo 3. To run with Docker: docker-compose up --build
echo.
pause
