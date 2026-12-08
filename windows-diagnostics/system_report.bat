@echo off
REM System Information Report Generator

set REPORT_FILE=system_report_%date:~-4,4%%date:~-7,2%%date:~-10,2%.txt

echo ======================================== > %REPORT_FILE%
echo     SYSTEM INFORMATION REPORT          >> %REPORT_FILE%
echo Generated: %date% %time%               >> %REPORT_FILE%
echo ======================================== >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [1] Operating System Information >> %REPORT_FILE%
echo -------------------------------- >> %REPORT_FILE%
systeminfo | findstr /B /C:"OS Name" /C:"OS Version" /C:"System Type" >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [2] Disk Information >> %REPORT_FILE%
echo -------------------- >> %REPORT_FILE%
wmic logicaldisk get size,freespace,caption >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [3] Memory Information >> %REPORT_FILE%
echo ---------------------- >> %REPORT_FILE%
wmic memorychip get capacity >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [4] Network Adapters >> %REPORT_FILE%
echo -------------------- >> %REPORT_FILE%
wmic nic get name,index >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [5] Installed Drivers >> %REPORT_FILE%
echo ----------------------- >> %REPORT_FILE%
driverquery >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [6] Network Adapters Configuration >> %REPORT_FILE%
echo ------------------------------------ >> %REPORT_FILE%
wmic nic config get caption, ipaddress, macaddress >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo [7] Running Processes >> %REPORT_FILE%
echo --------------------- >> %REPORT_FILE%
tasklist /FO:CSV | more >> %REPORT_FILE%
echo. >> %REPORT_FILE%

echo Report saved to: %REPORT_FILE%
echo.
pause