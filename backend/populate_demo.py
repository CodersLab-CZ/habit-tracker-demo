#!/usr/bin/env python3
"""
Simplified demo data script for HabitTracker
Properly handles Flask-Login session management
"""

import requests
import json
from datetime import datetime, timedelta
import random

BASE_URL = "http://localhost:5000/api"

def populate_demo_data():
    """Main function to populate demo data"""
    print("🚀 Setting up HabitTracker Demo Data...")
    print("=" * 50)
    
    # Create a session for all requests
    session = requests.Session()
    
    # Demo user credentials
    user_data = {
        "username": "demo_user",
        "email": "demo@example.com", 
        "password": "demo123"
    }
    
    # Try to register (will fail if exists)
    response = session.post(f"{BASE_URL}/auth/register", json=user_data)
    if response.status_code == 201:
        print("✅ Demo user created successfully")
    elif "exists" in response.text.lower():
        print("ℹ️  Demo user already exists")
    else:
        print(f"❌ Registration error: {response.text}")
        return
    
    # Login with the demo user
    response = session.post(f"{BASE_URL}/auth/login", json={
        "username": user_data["username"],
        "password": user_data["password"]
    })
    
    if response.status_code != 200:
        print(f"❌ Login failed: {response.text}")
        return
    
    print("✅ Logged in successfully")
    
    # Check existing habits first
    response = session.get(f"{BASE_URL}/habits")
    if response.status_code == 200:
        existing_habits = response.json()
        if existing_habits:
            print(f"ℹ️  Found {len(existing_habits)} existing habits")
            # Clear existing habits
            for habit in existing_habits:
                session.delete(f"{BASE_URL}/habits/{habit['id']}")
            print("✅ Cleared existing habits")
    
    # Create new habits
    habits = [
        {"name": "Morning Exercise", "schedule": "daily"},
        {"name": "Read 30 minutes", "schedule": "daily"},
        {"name": "Drink 8 glasses of water", "schedule": "daily"},
        {"name": "Meditate", "schedule": "daily"},
        {"name": "Practice coding", "schedule": "daily"},
        {"name": "Call family", "schedule": "weekly", "weekday": "Sunday"},
        {"name": "Review goals", "schedule": "weekly", "weekday": "Saturday"},
        {"name": "Clean workspace", "schedule": "weekly", "weekday": "Friday"}
    ]
    
    created_habits = []
    for habit in habits:
        response = session.post(f"{BASE_URL}/habits", json=habit)
        if response.status_code == 201:
            created_habits.append(response.json())
            print(f"✅ Created habit: {habit['name']}")
        else:
            print(f"❌ Failed to create {habit['name']}: {response.status_code}")
    
    if not created_habits:
        print("❌ No habits created, exiting")
        return
    
    # Create tracking data for the last 30 days
    print("\n📊 Creating tracking data...")
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    for habit in created_habits:
        current_date = start_date
        completed_days = 0
        
        while current_date <= end_date:
            # 70% completion rate
            if random.random() < 0.7:
                tracking_data = {
                    "habit_id": habit["id"],
                    "completed": True
                }
                
                response = session.post(
                    f"{BASE_URL}/tracker/{current_date.strftime('%Y-%m-%d')}",
                    json=tracking_data
                )
                
                if response.status_code == 200:
                    completed_days += 1
            
            current_date += timedelta(days=1)
        
        print(f"  • {habit['name']}: {completed_days}/30 days completed")
    
    print("\n" + "=" * 50)
    print("🎉 Demo data setup complete!")
    print("\n📱 You can now:")
    print("   1. Open http://localhost:3000")
    print("   2. Login with: demo_user / demo123")
    print("   3. Explore your habits with sample data!")

if __name__ == "__main__":
    try:
        populate_demo_data()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure Flask is running:")
        print("   cd backend")
        print("   source venv/bin/activate")
        print("   python app.py")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")