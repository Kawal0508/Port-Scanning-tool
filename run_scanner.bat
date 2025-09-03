@echo off
REM Enhanced Port Scanner - Windows Launcher
REM This batch file makes it easy to run the port scanner on Windows

echo Enhanced Port Scanner
echo ====================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.6 or higher from https://python.org
    pause
    exit /b 1
)

REM Check if port_scanner.py exists
if not exist "port_scanner.py" (
    echo ERROR: port_scanner.py not found in current directory
    echo Please make sure you're running this from the correct folder
    pause
    exit /b 1
)

REM Display usage information
echo Usage examples:
echo   %~nx0 192.168.1.1 22
echo   %~nx0 192.168.1.1 1-1024
echo   %~nx0 192.168.1.0/24 22
echo   %~nx0 192.168.1.1 22,80,443
echo.
echo For more options, run: python port_scanner.py --help
echo.

REM If arguments are provided, run the scanner
if not "%1"=="" (
    if not "%2"=="" (
        echo Running: python port_scanner.py %1 %2 %3 %4 %5 %6 %7 %8 %9
        echo.
        python port_scanner.py %1 %2 %3 %4 %5 %6 %7 %8 %9
    ) else (
        echo ERROR: Please provide both target and ports arguments
        echo Example: %~nx0 192.168.1.1 22
    )
) else (
    echo No arguments provided. Please specify target and ports.
    echo Example: %~nx0 192.168.1.1 22
)

echo.
pause
