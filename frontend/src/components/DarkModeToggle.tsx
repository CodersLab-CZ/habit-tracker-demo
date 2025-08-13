import React from 'react';
import { Sun, Moon } from 'lucide-react';
import { useDarkMode } from '../contexts/DarkModeContext';

const DarkModeToggle: React.FC = () => {
  const { isDarkMode, toggleDarkMode } = useDarkMode();

  return (
    <button
      onClick={toggleDarkMode}
      className="relative inline-flex h-10 w-20 items-center rounded-full bg-gray-200 dark:bg-gray-700 transition-colors duration-300 ease-in-out focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:ring-offset-2 dark:focus:ring-offset-gray-800"
      aria-label={`Switch to ${isDarkMode ? 'light' : 'dark'} mode`}
    >
      {/* Toggle circle */}
      <span
        className={`inline-block h-8 w-8 transform rounded-full bg-white dark:bg-gray-900 shadow-lg transition-transform duration-300 ease-in-out ${
          isDarkMode ? 'translate-x-10' : 'translate-x-1'
        }`}
      />
      
      {/* Sun icon */}
      <Sun 
        className={`absolute left-2 h-5 w-5 text-yellow-500 transition-opacity duration-300 ${
          isDarkMode ? 'opacity-0' : 'opacity-100'
        }`} 
      />
      
      {/* Moon icon */}
      <Moon 
        className={`absolute right-2 h-5 w-5 text-blue-400 transition-opacity duration-300 ${
          isDarkMode ? 'opacity-100' : 'opacity-0'
        }`} 
      />
    </button>
  );
};

export default DarkModeToggle; 