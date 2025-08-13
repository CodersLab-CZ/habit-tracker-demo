# HabitTracker Demo App - Quick Start Guide

## Prerequisites

- **Python 3.8+** - [Download here](https://www.python.org/downloads/)
- **Node.js 16+** - [Download here](https://nodejs.org/)
- **Git** - [Download here](https://git-scm.com/)

## Quick Start (Automated Setup)

1. **Clone and setup** (run this once):
   ```bash
   git clone <your-repo-url>
   cd coderslab-demo-1
   ./setup.sh
   ```

2. **Start the app** (run this every time):
   ```bash
   # Terminal 1 - Backend
   cd backend
   source venv/bin/activate
   python app.py
   
   # Terminal 2 - Frontend
   cd frontend
   npm start
   ```

3. **Open your browser**: http://localhost:3000

## Manual Setup

### Backend Setup
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## Features

- **Landing Page** - Beautiful introduction to the app
- **User Authentication** - Sign up, login, and profile management
- **Habit Tracker** - Calendar view for daily habit tracking
- **Add Habits** - Create and manage custom habits
- **Statistics** - Visual analytics with charts and graphs
- **User Profile** - Avatar, username, and contact details

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register` | User registration |
| POST | `/api/auth/login` | User login |
| POST | `/api/auth/logout` | User logout |
| GET | `/api/habits` | Get user habits |
| POST | `/api/habits` | Create new habit |
| PUT | `/api/habits/<id>` | Update habit |
| DELETE | `/api/habits/<id>` | Delete habit |
| GET | `/api/tracker/<date>` | Get tracker data |
| POST | `/api/tracker/<date>` | Track habit completion |
| GET | `/api/statistics` | Get habit statistics |
| GET | `/api/user/profile` | Get user profile |
| PUT | `/api/user/profile` | Update user profile |

## Database Schema

The app uses SQLite with three main tables:

- **Users** - User accounts and authentication
- **Habits** - Habit definitions and schedules
- **HabitLogs** - Daily habit completion tracking

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: React + TypeScript
- **Database**: SQLite
- **Styling**: Tailwind CSS
- **Charts**: Chart.js
- **Icons**: Lucide React

## Troubleshooting

### Common Issues

1. **Port already in use**:
   - Backend: Change port in `backend/app.py`
   - Frontend: Change port in `frontend/package.json`

2. **Database errors**:
   - Delete `database/habits.db` and restart backend

3. **CORS issues**:
   - Ensure backend is running on port 5000
   - Check `frontend/package.json` proxy setting

4. **Dependencies not found**:
   - Backend: `pip install -r requirements.txt`
   - Frontend: `npm install`

### Getting Help

- Check the console for error messages
- Ensure all dependencies are installed
- Verify both backend and frontend are running
- Check that ports 3000 and 5000 are available

## Usage

1. **Create Account**: Visit the landing page and sign up
2. **Add Habits**: Go to "Add Habits" to create your first habits
3. **Track Progress**: Use the "Tracker" page to mark habits as complete
4. **View Stats**: Check "Statistics" to see your progress over time
5. **Manage Profile**: Update your avatar and contact info in "Profile"

## Deployment

For production deployment:

1. **Backend**: Use Gunicorn + Nginx
2. **Frontend**: Build with `npm run build` and serve static files
3. **Database**: Consider PostgreSQL for production
4. **Environment**: Set proper environment variables

## License

This is a demo application. Feel free to use and modify as needed.

---

**Happy Habit Tracking!** 