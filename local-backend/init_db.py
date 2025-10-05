#!/usr/bin/env python3
"""
Initialize SQLite database for local development
Run this once to set up the database with sample data
"""

import os
import sys
from sqlalchemy import create_engine, text

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.config import get_config

def init_database():
    config = get_config()
    engine = create_engine(config["SQLALCHEMY_DATABASE_URI"])
    
    with engine.connect() as conn:
        # Create users table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                role VARCHAR(50) NOT NULL DEFAULT 'student',
                first_name VARCHAR(100),
                last_name VARCHAR(100),
                name VARCHAR(200) GENERATED ALWAYS AS (first_name || ' ' || last_name) STORED,
                graduation_year INTEGER,
                major VARCHAR(100),
                company VARCHAR(200),
                position VARCHAR(200),
                bio TEXT,
                skills TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """))
        
        # Create scholarships table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS scholarships (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                amount DECIMAL(10,2),
                deadline DATE,
                requirements TEXT,
                posted_by INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (posted_by) REFERENCES users(id)
            )
        """))
        
        # Create stories table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS stories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(255) NOT NULL,
                content TEXT NOT NULL,
                category VARCHAR(100),
                author_id INTEGER,
                is_featured BOOLEAN DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (author_id) REFERENCES users(id)
            )
        """))
        
        # Create opportunities table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title VARCHAR(255) NOT NULL,
                company VARCHAR(200) NOT NULL,
                description TEXT,
                type VARCHAR(50),
                location VARCHAR(200),
                requirements TEXT,
                posted_by INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (posted_by) REFERENCES users(id)
            )
        """))
        
        # Create applications table
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                opportunity_id INTEGER,
                opportunity_type VARCHAR(50),
                cover_letter TEXT,
                status VARCHAR(50) DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (opportunity_id) REFERENCES opportunities(id)
            )
        """))
        
        conn.commit()
        print("✅ Database tables created")
        
        # Check if admin user already exists
        result = conn.execute(text("SELECT COUNT(*) FROM users WHERE email = 'admin@alumni.local'"))
        admin_exists = result.scalar() > 0
        
        if admin_exists:
            print("✅ Admin user already exists")
        else:
            # Create admin user
            conn.execute(text("""
                INSERT INTO users (email, password, role, first_name, last_name, graduation_year, major)
                VALUES ('admin@alumni.local', 'ChangeMe123!', 'admin', 'Admin', 'User', 2020, 'Computer Science')
            """))
            print("✅ Admin user created")
        
        # Check if sample users exist
        result = conn.execute(text("SELECT COUNT(*) FROM users WHERE email = 'alice@example.com'"))
        alice_exists = result.scalar() > 0
        
        if not alice_exists:
            conn.execute(text("""
                INSERT INTO users (email, password, role, first_name, last_name, graduation_year, major)
                VALUES ('alice@example.com', 'password123', 'alumni', 'Alice', 'Johnson', 2020, 'Computer Science')
            """))
            print("✅ Sample alumni user created")
        
        result = conn.execute(text("SELECT COUNT(*) FROM users WHERE email = 'bob@example.com'"))
        bob_exists = result.scalar() > 0
        
        if not bob_exists:
            conn.execute(text("""
                INSERT INTO users (email, password, role, first_name, last_name, graduation_year, major)
                VALUES ('bob@example.com', 'password123', 'alumni', 'Bob', 'Smith', 2019, 'Business')
            """))
            print("✅ Sample alumni user created")
        
        result = conn.execute(text("SELECT COUNT(*) FROM users WHERE email = 'student@example.com'"))
        student_exists = result.scalar() > 0
        
        if not student_exists:
            conn.execute(text("""
                INSERT INTO users (email, password, role, first_name, last_name, graduation_year, major)
                VALUES ('student@example.com', 'password123', 'student', 'John', 'Doe', 2025, 'Computer Science')
            """))
            print("✅ Sample student user created")
        
        # Get user IDs for foreign keys
        alice_id = conn.execute(text("SELECT id FROM users WHERE email = 'alice@example.com'")).scalar()
        bob_id = conn.execute(text("SELECT id FROM users WHERE email = 'bob@example.com'")).scalar()
        
        # Create sample scholarships
        result = conn.execute(text("SELECT COUNT(*) FROM scholarships"))
        scholarship_count = result.scalar()
        
        if scholarship_count == 0:
            conn.execute(text("""
                INSERT INTO scholarships (title, description, amount, deadline, requirements, posted_by)
                VALUES ('Tech Innovation Scholarship', 'For students pursuing technology and innovation.', 5000.0, '2024-12-31', 'CS major, 3.5+ GPA', :alice_id)
            """), {"alice_id": alice_id})
            
            conn.execute(text("""
                INSERT INTO scholarships (title, description, amount, deadline, requirements, posted_by)
                VALUES ('Business Leadership Award', 'Supporting future business leaders.', 3000.0, '2024-11-30', 'Business major, leadership experience', :bob_id)
            """), {"bob_id": bob_id})
            print("✅ Sample scholarships created")
        
        # Create sample stories
        result = conn.execute(text("SELECT COUNT(*) FROM stories"))
        story_count = result.scalar()
        
        if story_count == 0:
            conn.execute(text("""
                INSERT INTO stories (title, content, category, author_id)
                VALUES ('From Campus to Google: My Journey', 'Starting as a CS student, I never imagined I would end up at Google...', 'Career Success', :alice_id)
            """), {"alice_id": alice_id})
            
            conn.execute(text("""
                INSERT INTO stories (title, content, category, author_id)
                VALUES ('Building Products That Matter', 'Product management taught me that technology is about solving real problems...', 'Career Advice', :bob_id)
            """), {"bob_id": bob_id})
            print("✅ Sample stories created")
        
        # Create sample opportunities
        result = conn.execute(text("SELECT COUNT(*) FROM opportunities"))
        opportunity_count = result.scalar()
        
        if opportunity_count == 0:
            conn.execute(text("""
                INSERT INTO opportunities (title, company, description, type, location, requirements, posted_by)
                VALUES ('Software Engineer Intern', 'Tech Corp', 'Join our engineering team for the summer', 'internship', 'San Francisco, CA', 'Python, React, SQL', :alice_id)
            """), {"alice_id": alice_id})
            
            conn.execute(text("""
                INSERT INTO opportunities (title, company, description, type, location, requirements, posted_by)
                VALUES ('Product Manager', 'StartupXYZ', 'Lead product development for our new platform', 'full-time', 'New York, NY', 'MBA, 3+ years experience', :bob_id)
            """), {"bob_id": bob_id})
            print("✅ Sample opportunities created")
        
        conn.commit()
        print("🎉 Database initialization complete!")
        print("\n📋 Sample Login Credentials:")
        print("Admin: admin@alumni.local / ChangeMe123!")
        print("Alumni: alice@example.com / password123")
        print("Alumni: bob@example.com / password123")
        print("Student: student@example.com / password123")

if __name__ == '__main__':
    init_database()
