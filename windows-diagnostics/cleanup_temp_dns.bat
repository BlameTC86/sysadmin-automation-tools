@echo off
REM Temp and DNS Cleanup Tool
REM Cleans temporary files and flushes DNS cache

echo ========================================
echo     TEMP & DNS CLEANUP TOOL
echo ========================================
echo.

echo [1] Cleaning temporary files...
echo --------------------------------
echo Cleaning user temp directory...
del /s /f /q "%temp%\*.*" 2>nul
echo Cleaning system temp directory...
del /s /f /q "C:\Windows\Temp\*.*" 2>nul
echo Temp files cleaned.
echo.

echo [2] Clearing DNS cache...
echo -------------------------
ipconfig /flushdns
echo DNS cache has been flushed.
echo.

echo ========================================
echo Cleanup completed successfully.
echo ========================================
echo.
pause