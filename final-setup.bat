@echo off
REM Complete Project Setup and Verification Script

setlocal enabledelayedexpansion

cd /d C:\Users\prabh\IdeaProjects\Test

echo.
echo ====================================================================
echo EVENT LEDGER PROJECT - FINAL SETUP AND VERIFICATION
echo ====================================================================
echo.

echo Step 1: Running file synchronization from src\prabhat...
echo.

REM Try to run node sync script first
if exist "node.exe" (
    echo Using Node.js to run sync...
    node sync-all-files.js
) else if exist "C:\Program Files\nodejs\node.exe" (
    echo Using Node.js to run sync...
    "C:\Program Files\nodejs\node.exe" sync-all-files.js
) else (
    echo Node.js not found in PATH
    echo Trying Python...
    if exist "python.exe" (
        python manual_sync.py
    ) else (
        echo Python not found either. Please run one of the sync scripts manually:
        echo   - node sync-all-files.js
        echo   - python manual_sync.py
        pause
        exit /b 1
    )
)

echo.
echo Step 2: Verifying critical exception files...
echo.

set ErrorCount=0

if exist "gateway\src\main\java\com\eventledger\gateway\exception\DuplicateEventException.java" (
    echo [OK] DuplicateEventException.java
) else (
    echo [MISSING] DuplicateEventException.java
    set /a ErrorCount+=1
)

if exist "gateway\src\main\java\com\eventledger\gateway\exception\GlobalExceptionHandler.java" (
    echo [OK] GlobalExceptionHandler.java
) else (
    echo [MISSING] GlobalExceptionHandler.java
    set /a ErrorCount+=1
)

if exist "gateway\src\main\java\com\eventledger\gateway\exception\ResourceNotFoundException.java" (
    echo [OK] ResourceNotFoundException.java
) else (
    echo [MISSING] ResourceNotFoundException.java
    set /a ErrorCount+=1
)

if exist "account-service\src\main\java\com\eventledger\account\config\TraceIdFilter.java" (
    echo [OK] TraceIdFilter.java
) else (
    echo [MISSING] TraceIdFilter.java
    set /a ErrorCount+=1
)

echo.
echo ====================================================================
if %ErrorCount% equ 0 (
    echo [SUCCESS] All files are in place!
    echo.
    echo Next steps:
    echo 1. Build the project: mvn clean install
    echo 2. Run the application: docker-compose up --build
    echo.
) else (
    echo [WARNING] %ErrorCount% critical files are still missing.
    echo Please check the sync operation or run the sync scripts manually.
    echo.
)

echo ====================================================================
pause
