@echo off
echo 🔥 Installing Flask 3.0.1 with compatible packages...
echo.

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Uninstall problematic packages
echo 🗑️  Uninstalling problematic packages...
pip uninstall Flask Flask-MySQLdb Flask-JWT-Extended Werkzeug -y

REM Install Flask 3.0.1
echo 📦 Installing Flask 3.0.1...
pip install Flask==3.0.1

REM Install compatible packages
echo 📦 Installing PyMySQL for direct MySQL connection...
pip install PyMySQL==1.1.0

echo 📦 Installing Flask-JWT-Extended...
pip install Flask-JWT-Extended==4.6.0

echo 📦 Installing other dependencies...
pip install python-dotenv==1.0.0 mysql-connector-python==8.2.0

REM Install Werkzeug with compatible version
echo 📦 Installing Werkzeug...
pip install "Werkzeug>=3.0.0"

echo.
echo ✅ Flask 3.0.1 setup complete!
echo 🔥 You now have the latest Flask version!
echo 🗄️  Using direct MySQL connection (no _app_ctx_stack issues)
echo 🚀 You can now run: python run.py
echo.
pause 