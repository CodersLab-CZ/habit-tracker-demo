#!/bin/bash

echo "Setting up HabitTracker Demo App..."

if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo "Node.js is not installed. Please install Node.js 16+ first."
    exit 1
fi

if ! command -v npm &> /dev/null; then
    echo "npm is not installed. Please install npm first."
    exit 1
fi

echo "Dependencies check passed!"

echo "Creating database directory..."
mkdir -p database

echo "Setting up Python backend..."
cd backend

echo "Creating Python virtual environment..."
python3 -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Backend setup complete!"
cd ..

echo "Setting up React frontend..."
cd frontend

echo "Installing Node.js dependencies..."
npm install

echo "Frontend setup complete!"
cd ..

echo ""
echo "Setup complete! Here's how to run the app:"
echo ""
echo "1. Start the backend (in one terminal):"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python app.py"
echo ""
echo "2. Start the frontend (in another terminal):"
echo "   cd frontend"
echo "   npm start"
echo ""
echo "3. Open your browser and go to: http://localhost:3000"
echo ""
echo "4. Create an account and start tracking your habits!"
echo ""
echo "Backend API will be available at: http://localhost:5000"
echo "Frontend will be available at: http://localhost:3000" 