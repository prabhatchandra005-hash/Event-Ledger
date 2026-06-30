@echo off
cd /d C:\Users\prabh\IdeaProjects\Test

echo Creating directory structure...

REM Gateway directories
mkdir gateway\src\main\java\com\eventledger\gateway\domain 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\service 2>nul
mkdir gateway\src\main\java\com\eventledger\gateway\controller 2>nul
mkdir gateway\src\main\resources 2>nul
mkdir gateway\src\test\java\com\eventledger\gateway 2>nul

REM Account-service directories
mkdir account-service\src\main\java\com\eventledger\account\domain 2>nul
mkdir account-service\src\main\java\com\eventledger\account\service 2>nul
mkdir account-service\src\main\java\com\eventledger\account\controller 2>nul
mkdir account-service\src\main\resources 2>nul
mkdir account-service\src\test\java\com\eventledger\account 2>nul

echo Directory structure created!
echo.
echo Now run: mvn clean install
echo Then: docker-compose up --build
pause
