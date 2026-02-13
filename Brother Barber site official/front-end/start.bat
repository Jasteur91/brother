@echo off
REM =============================================
REM BROTHER BARBER CREIL - START SCRIPT (WINDOWS)
REM =============================================

echo.
echo ================================================================
echo.
echo    BROTHER BARBER CREIL
echo    Premium American Barbershop
echo.
echo ================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo X Python is not installed. Please install Python 3.8+
    pause
    exit /b 1
)

echo [OK] Python detected

REM Navigate to backend directory
cd backend

REM Create virtual environment if it doesn't exist
if not exist "venv" (
    echo [*] Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo [*] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo [*] Installing dependencies...
pip install -r requirements.txt -q

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo [*] Creating .env file...
    copy .env.example .env
)

REM Run the application
echo.
echo [*] Starting Brother Barber API...
echo.
python app.py

pause
