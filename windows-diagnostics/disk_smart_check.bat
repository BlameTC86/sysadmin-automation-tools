@echo off
REM S.M.A.R.T. Disk Status Checker
REM Checks S.M.A.R.T. health status of all disks

echo ========================================
echo     S.M.A.R.T. DISK STATUS CHECKER
echo ========================================
echo.

echo Checking S.M.A.R.T. status for all drives...
echo.

wmic diskdrive get model, size, status /format:list

echo ========================================
echo S.M.A.R.T. Status Summary:
echo.
echo - "OK" = Disk is healthy
echo - "Pred Fail" = Disk may fail soon
echo - "Unknown" = Status cannot be determined
echo - "Error" = Disk has encountered an error
echo.
echo If any disk shows "Pred Fail" or "Error",
echo backup your data immediately.
echo ========================================
echo.
pause