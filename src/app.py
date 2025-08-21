from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
import pymysql
from flask_jwt_extended import (
    JWTManager, 
    create_access_token, 
    jwt_required, 
    get_jwt_identity, 
    set_access_cookies, 
    unset_jwt_cookies
)
from werkzeug.security import generate_password_hash, check_password_hash
import config
import os

app = Flask(__name__)

# Load configuration
app.config['JWT_SECRET_KEY'] = config.Config.JWT_SECRET_KEY
app.config['JWT_TOKEN_LOCATION'] = ['cookies']  # Look for token in cookies
app.config['JWT_COOKIE_SECURE'] = False  # True in production with HTTPS
app.config['JWT_COOKIE_CSRF_PROTECT'] = False  # Set to True in production
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = False  # Tokens don't expire for demo
app.secret_key = config.Config.SECRET_KEY  # For flash messages

# Initialize JWT
jwt = JWTManager(app)

def get_db_connection():
    """Get MySQL database connection"""
    return pymysql.connect(
        host=config.Config.MYSQL_HOST,
        user=config.Config.MYSQL_USER,
        password=config.Config.MYSQL_PASSWORD,
        database=config.Config.MYSQL_DB,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # Basic validation
        if not username or not password:
            flash('Username and password are required!', 'danger')
            return redirect(url_for('register'))
        
        if len(username) < 3:
            flash('Username must be at least 3 characters long!', 'danger')
            return redirect(url_for('register'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long!', 'danger')
            return redirect(url_for('register'))
        
        try:
            connection = get_db_connection()
            cursor = connection.cursor()
            
            # Check if user already exists
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            user = cursor.fetchone()
            
            if user:
                flash('Username already exists!', 'danger')
                return redirect(url_for('register'))
            
            # Hash password and create user
            hashed_password = generate_password_hash(password)
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_password))
            connection.commit()
            cursor.close()
            connection.close()
            
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
            
        except Exception as e:
            flash(f'Registration failed: {str(e)}', 'danger')
            return redirect(url_for('register'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if not username or not password:
            flash('Username and password are required!', 'danger')
            return redirect(url_for('login'))
        
        try:
            connection = get_db_connection()
            cursor = connection.cursor()
            
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            user = cursor.fetchone()
            cursor.close()
            connection.close()
            
            if user and check_password_hash(user['password'], password):
                # Create JWT token
                access_token = create_access_token(identity=username)
                response = redirect(url_for('dashboard'))
                set_access_cookies(response, access_token)
                flash('Login successful!', 'success')
                return response
            else:
                flash('Invalid username or password!', 'danger')
                
        except Exception as e:
            flash(f'Login failed: {str(e)}', 'danger')
    
    return render_template('login.html')

@app.route('/dashboard')
@jwt_required()
def dashboard():
    try:
        current_user = get_jwt_identity()
        return render_template('dashboard.html', username=current_user)
    except Exception as e:
        flash('Access denied. Please login again.', 'danger')
        return redirect(url_for('login'))

@app.route('/logout')
def logout():
    response = redirect(url_for('index'))
    unset_jwt_cookies(response)
    flash('You have been logged out successfully.', 'info')
    return response

@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

if __name__ == '__main__':
    print("🚀 Starting Flask JWT Authentication Application...")
    print("✨ Modern UI with beautiful design")
    print("🔐 JWT Authentication enabled")
    print("🗄️  Direct MySQL Database integration active")
    print("🔥 Flask 3.0.1 - Latest and Greatest!")
    print("🌐 Open your browser and go to: http://127.0.0.1:5000")
    print("⏹️  Press Ctrl+C to stop the server")
    print("=" * 50)
    app.run(debug=True, host='127.0.0.1', port=5000) 