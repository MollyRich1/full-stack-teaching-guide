"""
Debug script to help troubleshoot the Pledge Tracker Mini application.

This script will help identify common issues and provide solutions.
"""

import os
import sys
from flask import Flask

def check_environment():
    """Check if environment is properly set up."""
    print("🔍 Checking environment setup...")
    
    # Check if .env file exists
    if os.path.exists('.env'):
        print("✅ .env file found")
    else:
        print("❌ .env file not found - copying from env.example")
        if os.path.exists('env.example'):
            import shutil
            shutil.copy('env.example', '.env')
            print("✅ Created .env file from env.example")
        else:
            print("❌ env.example file not found")
    
    # Check if virtual environment is activated
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment is activated")
    else:
        print("⚠️  Virtual environment may not be activated")
        print("   Run: source venv/bin/activate (or venv\\Scripts\\activate on Windows)")

def check_dependencies():
    """Check if all required packages are installed."""
    print("\n🔍 Checking dependencies...")
    
    required_packages = [
        'flask', 'flask_sqlalchemy', 'flask_login', 
        'flask_migrate', 'flask_wtf', 'werkzeug'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - not installed")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
    else:
        print("✅ All required packages are installed")

def check_database():
    """Check database setup."""
    print("\n🔍 Checking database setup...")
    
    try:
        from app import create_app, db
        from models.user import User
        
        app = create_app()
        
        with app.app_context():
            # Check if database file exists (for SQLite)
            if app.config['SQLALCHEMY_DATABASE_URI'].startswith('sqlite'):
                db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
                if os.path.exists(db_path):
                    print("✅ Database file exists")
                else:
                    print("❌ Database file not found")
                    print("Run: flask db init && flask db migrate && flask db upgrade")
                    return False
            
            # Try to query the database
            try:
                user_count = User.query.count()
                print(f"✅ Database connection working - {user_count} users found")
                
                if user_count == 0:
                    print("⚠️  No users in database - run: python scripts/seed.py")
                    return False
                else:
                    print("✅ Database has users - ready to test login")
                    return True
                    
            except Exception as e:
                print(f"❌ Database query failed: {e}")
                print("Run: flask db init && flask db migrate && flask db upgrade")
                return False
                
    except Exception as e:
        print(f"❌ Database setup failed: {e}")
        return False

def test_app_creation():
    """Test if the app can be created without errors."""
    print("\n🔍 Testing app creation...")
    
    try:
        from app import create_app
        app = create_app()
        print("✅ App created successfully")
        
        # Test if we can get a test client
        with app.test_client() as client:
            response = client.get('/auth/login')
            if response.status_code == 200:
                print("✅ Login page loads successfully")
                return True
            else:
                print(f"❌ Login page failed with status {response.status_code}")
                return False
                
    except Exception as e:
        print(f"❌ App creation failed: {e}")
        return False

def main():
    """Run all debug checks."""
    print("🚀 Pledge Tracker Mini - Debug Script")
    print("=" * 50)
    
    check_environment()
    check_dependencies()
    
    db_ok = check_database()
    app_ok = test_app_creation()
    
    print("\n" + "=" * 50)
    if db_ok and app_ok:
        print("🎉 Everything looks good! Try running the app again.")
        print("\nNext steps:")
        print("1. Run: flask run")
        print("2. Open: http://localhost:5000")
        print("3. Login with: admin@pledgetracker.com / admin123")
    else:
        print("❌ Issues found. Please fix the problems above and try again.")
        print("\nCommon solutions:")
        print("1. Activate virtual environment: source venv/bin/activate")
        print("2. Install dependencies: pip install -r requirements.txt")
        print("3. Set up database: flask db init && flask db migrate && flask db upgrade")
        print("4. Seed database: python scripts/seed.py")

if __name__ == '__main__':
    main()
