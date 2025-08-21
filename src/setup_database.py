import mysql.connector
from mysql.connector import Error
import time

def test_connection(host, user, password, database=None):
    """Test MySQL connection with given credentials"""
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            connection_timeout=10
        )
        return connection, None
    except Error as e:
        return None, str(e)

def setup_database():
    print("🗄️  Setting up MySQL database for Flask JWT Auth...")
    print("=" * 50)
    
    # Configuration
    host = 'localhost'
    user = 'root'
    password = 'root'
    database = 'jwt_auth'
    
    connection = None
    try:
        print(f"🔌 Testing connection to MySQL server at {host}...")
        
        # Test connection to MySQL server (without database)
        connection, error = test_connection(host, user, password)
        if error:
            print(f"❌ Failed to connect to MySQL server: {error}")
            print("\n💡 Troubleshooting tips:")
            print("   1. Make sure MySQL server is running")
            print("   2. Check if MySQL is installed")
            print("   3. Verify username and password")
            print("   4. Try starting MySQL service")
            return False
        
        print("✅ Successfully connected to MySQL server!")
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database if it doesn't exist
            print(f"📁 Creating database '{database}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{database}`")
            print(f"✅ Database '{database}' created successfully or already exists")
            
            # Use the database
            cursor.execute(f"USE `{database}`")
            
            # Create users table
            print("👥 Creating users table...")
            create_users_table = """
            CREATE TABLE IF NOT EXISTS `users` (
                `id` INT AUTO_INCREMENT PRIMARY KEY,
                `username` VARCHAR(50) UNIQUE NOT NULL,
                `password` VARCHAR(255) NOT NULL,
                `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                `updated_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """
            cursor.execute(create_users_table)
            print("✅ Table 'users' created successfully or already exists")
            
            # Check if table has data
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"📊 Users table contains {user_count} user(s)")
            
            # Commit the changes
            connection.commit()
            print("\n🎉 Database setup completed successfully!")
            print("🚀 You can now run your Flask application!")
            
            return True
            
    except Error as e:
        print(f"❌ Database setup failed: {e}")
        print("\n💡 Common solutions:")
        print("   1. Check MySQL server status")
        print("   2. Verify database credentials")
        print("   3. Ensure MySQL user has CREATE privileges")
        return False
        
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()
            print("🔌 MySQL connection closed")

def main():
    """Main function to run database setup"""
    success = setup_database()
    
    if success:
        print("\n✅ Setup completed successfully!")
        print("🌐 Next steps:")
        print("   1. Create .env file with JWT_SECRET_KEY")
        print("   2. Run: python run.py")
        print("   3. Open: http://127.0.0.1:5000")
    else:
        print("\n❌ Setup failed. Please check the errors above.")
        print("💡 You can still run the app in simple mode:")
        print("   cd src && python app_simple.py")

if __name__ == "__main__":
    main() 