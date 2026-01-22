@echo off
REM Streamlit Frontend - Launch Script
REM This script installs streamlit and runs the web app

echo.
echo ====================================================================
echo  BOOKING AGENT FRONTEND - STREAMLIT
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

REM Check if streamlit is installed, if not install it
python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo [Step 1] Installing Streamlit...
    pip install -q streamlit>=1.28.0
    if %errorlevel% neq 0 (
        echo ERROR: Failed to install Streamlit
        pause
        exit /b 1
    )
    echo [Step 1] ✓ Streamlit installed successfully
) else (
    echo [Step 1] ✓ Streamlit already installed
)

REM Verify Streamlit installation
echo [Step 2] Verifying installation...
streamlit --version
echo.

REM Run Streamlit app
echo [Step 3] Starting Streamlit frontend...
echo.
echo ╔═══════════════════════════════════════════════════════════════╗
echo ║                                                               ║
echo ║           🌐 Booking Agent Frontend is Starting...           ║
echo ║                                                               ║
echo ║  The app will open in your default browser in a moment.       ║
echo ║                                                               ║
echo ║  If it doesn't open automatically, navigate to:              ║
echo ║  👉 http://localhost:8501                                    ║
echo ║                                                               ║
echo ║  ⭐ Features:                                                 ║
echo ║  • Create new bookings with a simple form                   ║
echo ║  • View booking status and confirmations                    ║
echo ║  • Check complete audit logs                                ║
echo ║  • Download booking details as JSON                         ║
echo ║  • Integrated with booking agent backend                    ║
echo ║                                                               ║
echo ║  Press Ctrl+C to stop the server                            ║
echo ║                                                               ║
echo ╚═══════════════════════════════════════════════════════════════╝
echo.

streamlit run src/streamlit_app.py --logger.level=info

if %errorlevel% neq 0 (
    echo.
    echo ====================================================================
    echo  ERROR: Streamlit failed to start
    echo ====================================================================
    echo.
    pause
    exit /b 1
)
