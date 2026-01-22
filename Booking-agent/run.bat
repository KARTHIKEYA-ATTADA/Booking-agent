@echo off
REM Booking Agent - Quick Start Script
REM This script sets up and runs the booking agent

echo.
echo ====================================================================
echo  BOOKING AGENT - QUICK START
echo ====================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher
    pause
    exit /b 1
)

REM Create virtual environment if it doesn't exist
if not exist venv (
    echo [Step 1] Creating virtual environment...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
echo [Step 2] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [Step 3] Installing dependencies...
pip install -q -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

REM Check for API key
echo [Step 4] Checking configuration...
if "%OPENAI_API_KEY%"=="" (
    echo WARNING: OPENAI_API_KEY environment variable not set
    echo.
    echo Please set your API key:
    echo   set OPENAI_API_KEY=your-key-here
    echo.
    echo Or edit .env file and run: python -m dotenv load
    pause
)

REM Run the booking agent
echo [Step 5] Running booking agent...
echo.
python src/booking_agent.py %*

REM Check exit code
if %errorlevel% equ 0 (
    echo.
    echo ====================================================================
    echo  SUCCESS: Booking agent completed successfully
    echo ====================================================================
    echo.
    echo Check the outputs:
    echo   - data/outputs/booking_output.json
    echo   - data/outputs/booking_log.json
    echo.
) else (
    echo.
    echo ====================================================================
    echo  ERROR: Booking agent failed
    echo ====================================================================
    echo.
)

pause
