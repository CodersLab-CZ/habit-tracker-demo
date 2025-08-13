import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './contexts/AuthContext';
import { DarkModeProvider } from './contexts/DarkModeContext';
import LandingPage from './pages/LandingPage';
import LoginPage from './pages/LoginPage';
import TrackerPage from './pages/TrackerPage';
import AddHabitsPage from './pages/AddHabitsPage';
import StatisticsPage from './pages/StatisticsPage';
import UserProfilePage from './pages/UserProfilePage';
import Navigation from './components/Navigation';
import './App.css';

const PrivateRoute: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const { user } = useAuth();
  return user ? <>{children}</> : <Navigate to="/login" />;
};

const App: React.FC = () => {
  return (
    <DarkModeProvider>
      <AuthProvider>
        <Router>
          <div className="App">
            <Routes>
              <Route path="/" element={<LandingPage />} />
              <Route path="/login" element={<LoginPage />} />
              <Route
                path="/tracker"
                element={
                  <PrivateRoute>
                    <Navigation />
                    <TrackerPage />
                  </PrivateRoute>
                }
              />
              <Route
                path="/add-habits"
                element={
                  <PrivateRoute>
                    <Navigation />
                    <AddHabitsPage />
                  </PrivateRoute>
                }
              />
              <Route
                path="/statistics"
                element={
                  <PrivateRoute>
                    <Navigation />
                    <StatisticsPage />
                  </PrivateRoute>
                }
              />
              <Route
                path="/profile"
                element={
                  <PrivateRoute>
                    <Navigation />
                    <UserProfilePage />
                  </PrivateRoute>
                }
              />
            </Routes>
          </div>
        </Router>
      </AuthProvider>
    </DarkModeProvider>
  );
};

export default App; 