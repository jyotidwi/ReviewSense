@echo off
echo 🚀 Starting Flask JWT Authentication Project...
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found!
    echo 💡 Please create it first: python -m venv venv
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Check if requirements are installed
echo 📦 Checking dependencies...
pip show Flask >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Dependencies not installed. Installing now...
    pip install -r requirements.txt
)

REM Set up database
echo 🗄️  Setting up database...
cd src
python setup_database.py
cd ..

REM Create .env file if it doesn't exist
if not exist "src\.env" (
    echo 🔐 Creating .env file...
    echo JWT_SECRET_KEY=your-very-secret-key-here-change-this-in-production > src\.env
    echo ⚠️  Please update the JWT_SECRET_KEY in src\.env
)

REM Start the application
echo 🌐 Starting Flask application...
echo 🎯 Open your browser to: http://127.0.0.1:5000
echo ⏹️  Press Ctrl+C to stop the server
echo.
python run.py

pause 