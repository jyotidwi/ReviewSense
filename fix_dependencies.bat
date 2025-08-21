@echo off
echo 🔧 Fixing Flask dependency compatibility issues...
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Uninstall problematic packages
echo 🗑️  Uninstalling incompatible packages...
pip uninstall Flask Flask-MySQLdb Flask-JWT-Extended Werkzeug -y

REM Install compatible versions
echo 📦 Installing compatible versions...
pip install -r requirements.txt

echo.
echo ✅ Dependencies fixed! You can now run:
echo    python run.py
echo.
pause 