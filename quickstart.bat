@echo off
REM Port Scanner - Quick Start Batch File for Windows
REM This file provides easy access to common scanning commands

:menu
cls
echo.
echo ╔══════════════════════════════════════════════════════════════╗
echo ║           PORT SCANNER - Quick Start Menu (Windows)          ║
echo ╚══════════════════════════════════════════════════════════════╝
echo.
echo 1. Scan Localhost Common Ports
echo 2. Scan Localhost with Banner Grabbing  
echo 3. Scan IP Address (will prompt for IP)
echo 4. Quick Port Range Scan
echo 5. Full Help
echo 6. View Results Log
echo 7. Exit
echo.

set /p choice="Select option (1-7): "

if "%choice%"=="1" goto scan_localhost
if "%choice%"=="2" goto scan_localhost_banner
if "%choice%"=="3" goto scan_custom_ip
if "%choice%"=="4" goto scan_range
if "%choice%"=="5" goto help
if "%choice%"=="6" goto view_log
if "%choice%"=="7" goto end

echo Invalid choice. Please try again.
timeout /t 2
goto menu

:scan_localhost
echo.
echo Scanning localhost on common ports...
python port_scanner.py -t localhost -p 21,22,80,110,143,443,445,3306,3389,8080,8443
pause
goto menu

:scan_localhost_banner
echo.
echo Scanning localhost with banner grabbing...
python port_scanner.py -t localhost -p 80,443,8080 -b
pause
goto menu

:scan_custom_ip
echo.
set /p ip="Enter target IP address: "
echo.
python port_scanner.py -t %ip% -p 1-1000
pause
goto menu

:scan_range
echo.
set /p target="Enter target (IP or hostname): "
echo.
python port_scanner.py -t %target% -p 1-1000 --threads 150
pause
goto menu

:help
echo.
python port_scanner.py -h
pause
goto menu

:view_log
echo.
if exist port_scan.log (
    echo Showing last 50 lines of port_scan.log:
    echo.
    more +0 port_scan.log
) else (
    echo No log file found. Run a scan first.
)
pause
goto menu

:end
echo Thank you for using Port Scanner!
exit /b
