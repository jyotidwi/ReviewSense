import os

# Try to load .env file, but don't fail if there are issues
try:
    from dotenv import load_dotenv
    load_dotenv()
except Exception as e:
    print(f"⚠️  Warning: Could not load .env file: {e}")
    print("💡 Using default configuration values")

class Config:
    # Database Configuration
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'root')
    MYSQL_DB = os.getenv('MYSQL_DB', 'jwt_auth')
    
    # JWT Configuration
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'your-very-secret-key-here-change-this-in-production')
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'super-secret-key-2024-change-this-in-production')
    
    # Debug Configuration
    DEBUG = os.getenv('FLASK_DEBUG', 'True').lower() == 'true'
    
    # Database Connection Timeout
    MYSQL_CONNECT_TIMEOUT = 10
    
    # JWT Token Expiration (in seconds) - 24 hours for demo
    JWT_ACCESS_TOKEN_EXPIRES = 86400 