#!/usr/bin/env python3
"""
Flask JWT Authentication Application
Run this script to start the Flask development server with full database functionality
"""

import os
import sys

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# Change to the src directory
os.chdir(os.path.join(os.path.dirname(__file__), 'src'))

# Import and run the Flask app
from app import app

if __name__ == '__main__':
    print("🚀 Starting Flask JWT Authentication Application...")
    print("✨ Modern UI with beautiful design")
    print("🔐 JWT Authentication enabled")
    print("🗄️  Direct MySQL Database integration active")
    print("🔥 Flask 3.0.1 - Latest and Greatest!")
    print("🌐 Open your browser and go to: http://127.0.0.1:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 50)
    
    # Run the app with proper configuration
    app.run(
        debug=True, 
        host='127.0.0.1', 
        port=5000,
        use_reloader=True
    ) 