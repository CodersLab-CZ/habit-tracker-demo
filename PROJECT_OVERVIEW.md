# HabitTracker Demo App - Project Overview

## Project Summary

A full-stack habit tracking application built with modern web technologies.
The app allows users to create, track, and analyze their daily habits with an intuitive interface.

## Architecture

```
coderslab-demo-1/
├── backend/                # Flask API Server
│   ├── instance/
│   │   ├── app.db          # SQLite db
│   ├── app.py              # Main Flask application
│   ├── requirements.txt    # Python dependencies
│   └── demo_data.py        # Demo data population script
├── frontend/               # React Frontend
│   ├── src/
│   │   ├── components/     # Reusable UI components
│   │   ├── contexts/       # React contexts (Auth)
│   │   ├── pages/          # Page components
│   │   ├── App.tsx         # Main app component
│   │   └── index.tsx       # App entry point
│   ├── public/             # Static assets
│   ├── package.json        # Node.js dependencies
│   └── tailwind.config.js  # Tailwind CSS configuration
├── setup.sh               # Automated setup script
├── QUICKSTART.md          # Quick start guide
└── README.md              # Project documentation
```

## Frontend Features

### 1. Landing Page (`/`)
- **Hero Section**: Compelling introduction with call-to-action

### 2. Authentication (`/login`)
- **Dual Mode**: Login and registration in single component
- **Form Validation**: Real-time error handling
- **Password Toggle**: Show/hide password functionality

### 3. Habit Tracker (`/tracker`)
- **Calendar View**: Monthly calendar with habit tracking
- **Interactive Days**: Click to view and modify habits
- **Visual Indicators**: Green checkmarks for completed habits
- **Month Navigation**: Previous/next month controls
- **Real-time Updates**: Instant habit completion tracking

### 4. Add Habits (`/add-habits`)
- **Form Interface**: Create new habits with schedules
- **Schedule Options**: Daily, weekly
- **Edit/Delete**: Modify existing habits
- **Validation**: Required field validation
- **Success Feedback**: Visual confirmation of actions

### 5. Statistics (`/statistics`)
- **Line Chart**: Daily habit completion trends
- **Pie Chart**: Individual habit performance

### 6. User Profile (`/profile`)
- **Avatar Management**: Upload and edit profile pictures
- **Contact Information**: Editable email and details
- **Account Stats**: Member since, user ID, status
- **Edit Mode**: Toggle between view and edit states

## Backend Features

### 1. User Management
- **Registration**: Username, email, password
- **Authentication**: Secure login with session management
- **Profile Updates**: Modify user information
- **Password Hashing**: Secure password storage

### 2. Habit Management
- **CRUD Operations**: Create, read, update, delete habits
- **User Isolation**: Habits are user-specific
- **Schedule Support**: Flexible scheduling options
- **Validation**: Input validation and error handling

### 3. Tracking System
- **Daily Logging**: Track habit completion by date
- **Bulk Operations**: Efficient data retrieval
- **Data Integrity**: Consistent tracking across time periods

### 4. Analytics Engine
- **Completion Rates**: Calculate habit success percentages
- **Time-based Analysis**: Support for different time ranges
- **Performance Metrics**: Comprehensive habit statistics

### 5. Database Design
- **SQLite**: Lightweight, file-based database
- **Relationships**: Proper foreign key constraints
- **Indexing**: Optimized for common queries
- **Migration Support**: Easy database schema updates

## Key Technologies

### Frontend
- **React 18**: Modern React with hooks and functional components
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **React Router**: Client-side routing
- **Chart.js**: Interactive charts and graphs
- **Lucide React**: Beautiful, consistent icons
- **Date-fns**: Date manipulation

### Backend
- **Flask**: Lightweight Python web framework
- **SQLAlchemy**: Python ORM for database operations
- **Flask-Login**: User session management
- **Flask-CORS**: Cross-origin resource sharing
- **Werkzeug**: Security utilities (password hashing)

### Database
- **SQLite**: Serverless, file-based database
- **ACID Compliance**: Reliable data transactions
- **Lightweight**: No server setup required

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- Git

### Quick Setup
```bash
# Clone and setup
git clone <repo-url>
cd coderslab-demo-1
./setup.sh

# Start backend
cd backend
source venv/bin/activate
python app.py

# Start frontend (new terminal)
cd frontend
npm start
```

### Demo Data
```bash
# After starting backend
cd backend
python mi
python demo_data.py
```
---

**This demo app showcases modern full-stack development practices with a focus on user experience, code quality, and scalability.** 