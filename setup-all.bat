@echo off
setlocal enabledelayedexpansion

cd /d C:\Users\prabh\IdeaProjects\Test

echo Creating complete Event Ledger project structure...
echo.

REM Create all gateway directories
echo Creating gateway directories...
for %%D in (
  "gateway\src\main\java\com\eventledger\gateway\domain"
  "gateway\src\main\java\com\eventledger\gateway\service"
  "gateway\src\main\java\com\eventledger\gateway\controller"
  "gateway\src\main\resources"
  "gateway\src\test\java\com\eventledger\gateway"
) do (
  if not exist "%%D" mkdir "%%D" 2>nul
)

REM Create all account-service directories
echo Creating account-service directories...
for %%D in (
  "account-service\src\main\java\com\eventledger\account\domain"
  "account-service\src\main\java\com\eventledger\account\service"
  "account-service\src\main\java\com\eventledger\account\controller"
  "account-service\src\main\resources"
  "account-service\src\test\java\com\eventledger\account"
) do (
  if not exist "%%D" mkdir "%%D" 2>nul
)

echo.
echo ===================================
echo Directory structure created!
echo ===================================
echo.
echo Next steps:
echo 1. Refresh your IntelliJ project (File ^> Sync with File System)
echo 2. Run: mvn clean install
echo 3. Run: docker-compose up --build
echo.
pause
