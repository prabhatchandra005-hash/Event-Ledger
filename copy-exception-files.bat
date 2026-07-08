@echo off
REM This script creates the exception directory and copies exception files
cd /d C:\Users\prabh\IdeaProjects\Test

REM Create exception directory
if not exist "gateway\src\main\java\com\eventledger\gateway\exception" (
    mkdir gateway\src\main\java\com\eventledger\gateway\exception
    echo Created exception directory
)

REM Copy exception files from source
xcopy /Y "src\prabhat\gateway\src\main\java\com\eventledger\gateway\exception\*.java" "gateway\src\main\java\com\eventledger\gateway\exception\"

echo Exception files copied successfully
