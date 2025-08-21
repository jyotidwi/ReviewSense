@echo off
echo 🔥 Upgrading to Flask 3.0.1 with compatible packages...
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Uninstall old packages
echo 🗑️  Uninstalling old packages...
pip uninstall Flask Flask-MySQLdb Flask-JWT-Extended Werkzeug -y

REM Install Flask 3.0.1 and compatible packages
echo 📦 Installing Flask 3.0.1 and compatible packages...
pip install Flask==3.0.1

REM Install other packages one by one to ensure compatibility
echo 📦 Installing Flask-MySQLdb...
pip install Flask-MySQLdb==1.0.1

echo 📦 Installing Flask-JWT-Extended...
pip install Flask-JWT-Extended==4.6.0

echo 📦 Installing other dependencies...
pip install PyMySQL==1.1.0 python-dotenv==1.0.0 mysql-connector-python==8.2.0

REM Install Werkzeug with compatible version
echo 📦 Installing Werkzeug...
pip install "Werkzeug>=3.0.0"

echo.
echo ✅ Flask 3.0.1 setup complete!
echo 🔥 You now have the latest Flask version!
echo 🚀 You can now run: python run.py
echo.
pause 