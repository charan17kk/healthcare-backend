@echo off
echo =========================================
echo Healthcare Backend Setup
echo =========================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed. Please install Python 3.8+ first.
    pause
    exit /b 1
)

REM Check if pip is installed
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: pip is not installed. Please install pip first.
    pause
    exit /b 1
)

echo ✓ Python and pip are available

REM Create virtual environment if it doesn't exist
if not exist "healthcare_env" (
    echo Creating virtual environment...
    python -m venv healthcare_env
    echo ✓ Virtual environment created
) else (
    echo ✓ Virtual environment already exists
)

REM Activate virtual environment
echo Activating virtual environment...
call healthcare_env\Scripts\activate.bat
echo ✓ Virtual environment activated

REM Install requirements
echo Installing Python packages...
pip install -r requirements.txt
echo ✓ Python packages installed

REM Check if .env file exists
if not exist ".env" (
    echo Warning: .env file not found. Please create one with your database settings.
    echo You can copy from .env.example if available.
) else (
    echo ✓ .env file found
)

REM Run Django setup
echo Running Django migrations...
python manage.py makemigrations
python manage.py migrate
echo ✓ Database migrations completed

echo.
echo =========================================
echo Setup completed successfully!
echo =========================================
echo.
echo Next steps:
echo 1. Make sure PostgreSQL is running
echo 2. Update .env file with your database credentials
echo 3. Create a superuser: python manage.py createsuperuser
echo 4. Start the server: python manage.py runserver
echo.
echo The API will be available at: http://localhost:8000/
echo Admin panel will be available at: http://localhost:8000/admin/
echo.
pause