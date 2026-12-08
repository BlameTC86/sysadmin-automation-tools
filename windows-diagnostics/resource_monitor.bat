@echo off
REM Resource Monitor Tool
REM Monitors CPU and RAM usage in real-time

echo ========================================
echo     RESOURCE MONITOR TOOL
echo ========================================
echo.

echo CPU Usage:
echo ----------
wmic cpu get loadpercentage

echo.
echo Available Memory (MB):
echo ---------------------
wmic OS get FreePhysicalMemory, TotalVisibleMemorySize /format:list

echo.
echo ========================================
echo Press any key to exit...
echo ========================================
pause >nul