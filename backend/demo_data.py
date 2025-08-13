#!/usr/bin/env python3
"""
Demo data script for HabitTracker
Run this after starting the app to populate with sample data
"""

import requests
import json
from datetime import datetime, timedelta
import random

BASE_URL = "http://localhost:5000/api"

def create_demo_user():
    """Create a demo user account"""
    user_data = {
        "username": "demo_user",
        "email": "demo@example.com",
        "password": "demo123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        if response.status_code == 201:
            print("✅ Demo user created successfully")
            return user_data
        else:
            print(f"❌ Failed to create demo user: {response.text}")
            return None
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure the Flask app is running.")
        return None

def login_user(credentials):
    """Login with demo user credentials"""
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=credentials)
        if response.status_code == 200:
            print("✅ Demo user logged in successfully")
            return response.cookies
        else:
            print(f"❌ Failed to login: {response.text}")
            return None
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend. Make sure the Flask app is running.")
        return None

def create_demo_habits(cookies):
    """Create sample habits"""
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
        try:
            response = requests.post(
                f"{BASE_URL}/habits", 
                json=habit,
                cookies=cookies
            )
            if response.status_code == 201:
                created_habits.append(response.json())
                print(f"✅ Created habit: {habit['name']}")
            else:
                print(f"❌ Failed to create habit {habit['name']}: {response.text}")
        except requests.exceptions.ConnectionError:
            print("❌ Cannot connect to backend.")
            return []
    
    return created_habits

def create_demo_tracking_data(cookies, habits):
    """Create sample tracking data for the last 30 days"""
    if not habits:
        print("❌ No habits to track")
        return
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=30)
    
    print("📊 Creating demo tracking data...")
    
    for habit in habits:
        current_date = start_date
        while current_date <= end_date:
            # Randomly complete habits (70% completion rate)
            if random.random() < 0.7:
                try:
                    tracking_data = {
                        "habit_id": habit["id"],
                        "completed": True
                    }
                    
                    response = requests.post(
                        f"{BASE_URL}/tracker/{current_date.strftime('%Y-%m-%d')}",
                        json=tracking_data,
                        cookies=cookies
                    )
                    
                    if response.status_code != 200:
                        print(f"⚠️  Warning: Failed to track habit {habit['name']} for {current_date.strftime('%Y-%m-%d')}")
                        
                except requests.exceptions.ConnectionError:
                    print("❌ Cannot connect to backend.")
                    return
            
            current_date += timedelta(days=1)
    
    print("✅ Demo tracking data created successfully")

def main():
    """Main function to run the demo data setup"""
    print("🚀 Setting up HabitTracker Demo Data...")
    print("=" * 50)
    
    # Check if backend is running
    try:
        response = requests.get(f"{BASE_URL}/auth/register")
        if response.status_code == 405:  # Method not allowed means endpoint exists
            print("✅ Backend is running")
        else:
            print("⚠️  Backend response unexpected")
    except requests.exceptions.ConnectionError:
        print("❌ Backend is not running. Please start the Flask app first:")
        print("   cd backend")
        print("   source venv/bin/activate")
        print("   python app.py")
        return
    
    # Create demo user
    user_credentials = create_demo_user()
    if not user_credentials:
        print("❌ Cannot proceed without demo user")
        return
    
    # Login
    cookies = login_user(user_credentials)
    if not cookies:
        print("❌ Cannot proceed without login")
        return
    
    # Create habits
    habits = create_demo_habits(cookies)
    if not habits:
        print("❌ Cannot proceed without habits")
        return
    
    # Create tracking data
    create_demo_tracking_data(cookies, habits)
    
    print("=" * 50)
    print("🎉 Demo data setup complete!")
    print("")
    print("📱 You can now:")
    print("   1. Open http://localhost:3000 in your browser")
    print("   2. Login with: demo_user / demo123")
    print("   3. Explore the app with sample data")
    print("")
    print("📊 Sample habits created:")
    for habit in habits:
        print(f"   • {habit['name']} ({habit['schedule']})")

if __name__ == "__main__":
    main() 