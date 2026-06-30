@echo off
REM Quick Start Script for Event Ledger Project (Windows)

setlocal enabledelayedexpansion

echo ==========================================
echo Event Ledger Project - Quick Start
echo ==========================================
echo.

REM Check Java
echo [1/4] Checking Java installation...
java -version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Java is not installed. Please install Java 17 or later.
    pause
    exit /b 1
)
for /f "tokens=3" %%i in ('java -version 2^>^&1 ^| find "version"') do set JAVA_VER=%%i
echo Java version: %JAVA_VER%
echo.

REM Check Maven
echo [2/4] Checking Maven installation...
mvn -version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Maven is not installed. Please install Maven 3.8 or later.
    pause
    exit /b 1
)
echo Maven found
echo.

REM Build
echo [3/4] Building project...
call mvn clean install -DskipTests
if errorlevel 1 (
    echo Build failed!
    pause
    exit /b 1
)
echo Build complete
echo.

REM Run with Docker
echo [4/4] Checking Docker...
docker --version >nul 2>&1
if errorlevel 1 (
    echo Docker not found. Starting services locally instead.
    echo.
    echo Starting Account Service on port 8081...
    start "Account Service" cmd /k "cd account-service && mvn spring-boot:run"
    timeout /t 5
    
    echo Starting Gateway on port 8080...
    start "Gateway" cmd /k "cd gateway && mvn spring-boot:run"
    
    echo.
    echo ==========================================
    echo Services started!
    echo ==========================================
    echo Gateway:         http://localhost:8080
    echo Account Service: http://localhost:8081
    echo.
) else (
    echo Docker found. Starting with Docker Compose...
    docker-compose up --build
)

pause
