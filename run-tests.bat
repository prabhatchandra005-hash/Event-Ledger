@echo off
REM Test Script for Event Ledger Project (Windows)

setlocal enabledelayedexpansion

echo ==========================================
echo Running Event Ledger Tests
echo ==========================================
echo.

echo Running all tests...
call mvn test

if errorlevel 1 (
    echo Tests failed!
    pause
    exit /b 1
)

echo.
echo Running Gateway tests specifically...
call mvn test -pl gateway

echo.
echo Running Account Service tests specifically...
call mvn test -pl account-service

echo.
echo Running integration tests...
call mvn test -Dtest=EventServiceIntegrationTest
call mvn test -Dtest=AccountServiceIntegrationTest

echo.
echo ==========================================
echo All tests completed successfully!
echo ==========================================
echo.
pause
