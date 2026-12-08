@echo off
REM Disable Telemetry Tool
REM Blocks Windows telemetry domains via hosts file
REM Requires administrator privileges

echo ========================================
echo     DISABLE TELEMETRY TOOL
echo ========================================
echo.

REM Check for administrator privileges
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script requires administrator privileges.
    echo Please run as administrator.
    echo.
    pause
    exit /b 1
)

set HOSTS_FILE=%SystemRoot%\System32\drivers\etc\hosts
set TELEMETRY_IPS=0.0.0.0
set LINES_TO_ADD=vortex.data.microsoft.com settings-win.data.microsoft.com telemetry.microsoft.com telemetry.urs.microsoft.com

echo Adding telemetry blocking entries to hosts file...

REM Backup original hosts file
if exist "%HOSTS_FILE%.backup" (
    echo Backup already exists.
) else (
    copy "%HOSTS_FILE%" "%HOSTS_FILE%.backup" >nul
    echo Created backup: %HOSTS_FILE%.backup
)

echo.
echo Adding the following entries:
for %%i in (%LINES_TO_ADD%) do (
    echo %TELEMETRY_IPS% %%i
    echo %TELEMETRY_IPS% %%i >> "%HOSTS_FILE%"
)

echo.
echo ========================================
echo Telemetry domains have been blocked.
echo To revert changes, restore from %HOSTS_FILE%.backup
echo ========================================
echo.
pause