@echo off
REM Network Diagnostic Tool
REM Checks network connectivity and configuration

echo ========================================
echo     NETWORK DIAGNOSTIC TOOL
echo ========================================
echo.

echo [1] Checking IP Configuration...
echo --------------------------------
ipconfig /all
echo.

echo [2] Checking Network Connectivity...
echo -----------------------------------
ping 8.8.8.8 -n 4
echo.

echo [3] Checking DNS Resolution...
echo ------------------------------
nslookup google.com
echo.

echo [4] Checking Routing Table (IPv4)...
echo ------------------------------------
route print -4
echo.

echo [5] Checking Active Connections...
echo ---------------------------------
netstat -an | findstr ESTABLISHED
echo.

echo [6] Checking Listening Ports...
echo ------------------------------
netstat -ano | findstr LISTENING
echo.

echo ========================================
echo Diagnostic complete. Results above.
echo ========================================
pause