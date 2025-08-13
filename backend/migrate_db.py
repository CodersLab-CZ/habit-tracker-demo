#!/usr/bin/env python3
"""
Simple database migration script to add weekly habit fields
"""

import sqlite3
import os

def migrate_database():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "instance", "app.db")
    
    print(f"\n\n DB PATH: {db_path} \n\n")
    
    if not os.path.exists(db_path):
        print("Database file not found. Please run the Flask app first to create the database.")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        # Check if columns already exist
        cursor.execute("PRAGMA table_info(habit)")
        columns = [column[1] for column in cursor.fetchall()]
        
        if 'weekday' not in columns:
            print("Adding 'weekday' column to habit table...")
            cursor.execute("ALTER TABLE habit ADD COLUMN weekday TEXT")
        
        if 'time' not in columns:
            print("Adding 'time' column to habit table...")
            cursor.execute("ALTER TABLE habit ADD COLUMN time TEXT")
        
        conn.commit()
        print("Database migration completed successfully!")
        
        # Show current table structure
        cursor.execute("PRAGMA table_info(habit)")
        print("\nCurrent habit table structure:")
        for column in cursor.fetchall():
            print(f"  {column[1]} ({column[2]})")
            
    except Exception as e:
        print(f"Error during migration: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database() 