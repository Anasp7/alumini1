#!/usr/bin/env python3
"""
Local development server startup script
Run this to start the backend server locally
"""

import os
import sys

# Try to load environment variables from .env file if it exists
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("Note: python-dotenv not installed. Using system environment variables only.")

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app

def check_and_init_db():
    """Check if database exists, if not, initialize it"""
    db_path = os.path.join(os.path.dirname(__file__), 'alumni_local.db')
    if not os.path.exists(db_path):
        print("🗄️ Database not found. Initializing database...")
        try:
            from init_db import init_database
            init_database()
        except Exception as e:
            print(f"❌ Error initializing database: {e}")
            print("You can run 'python init_db.py' manually to initialize the database")
            return False
    return True

if __name__ == '__main__':
    print("🚀 Starting Alumni Connect Backend Server...")
    
    # Check and initialize database if needed
    if not check_and_init_db():
        print("❌ Database initialization failed. Please fix the issue and try again.")
        sys.exit(1)
    
    app = create_app()
    print("📍 Server will be available at: http://localhost:5000")
    print("🔗 API endpoints available at: http://localhost:5000/api/")
    print("💡 Press Ctrl+C to stop the server")
    print("-" * 50)
    
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True,
        threaded=True
    )
